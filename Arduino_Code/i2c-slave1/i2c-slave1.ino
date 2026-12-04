#include "Arduino.h"
#include "driver/i2c_slave.h"

// I2C Slave 1  —  address 0x08
// -----------------------------
// Uses ESP-IDF 5.x native I2C slave API (Wire slave mode broken on ESP32C6 w/ IDF 5.5.2)
// Wiring: connect D4(SDA), D5(SCL), GND to master and slave 2.

#define MY_ADDRESS  0x08
#define SDA_PIN     22   // D4
#define SCL_PIN     23   // D5

static i2c_slave_dev_handle_t slave_handle = NULL;
static uint8_t rx_buf[4];
static volatile uint8_t lastReceived = 0;
static volatile bool    newData      = false;

// ISR callback — fires when master finishes sending data to us
static bool IRAM_ATTR recv_done_cb(i2c_slave_dev_handle_t handle,
                                   const i2c_slave_rx_done_event_data_t *evt,
                                   void *arg) {
  lastReceived = evt->buffer[0];
  newData = true;
  return false;
}

void setup() {
  Serial.begin(115200);
  delay(1000);

  i2c_slave_config_t cfg = {};
  cfg.i2c_port        = I2C_NUM_0;
  cfg.sda_io_num      = (gpio_num_t)SDA_PIN;
  cfg.scl_io_num      = (gpio_num_t)SCL_PIN;
  cfg.clk_source      = I2C_CLK_SRC_DEFAULT;
  cfg.send_buf_depth  = 64;
  cfg.slave_addr      = MY_ADDRESS;
  cfg.addr_bit_len    = I2C_ADDR_BIT_LEN_7;
  cfg.intr_priority   = 0;
  cfg.flags.stretch_en = 0;  // don't stretch — prevents permanent SCL lockup

  esp_err_t err = i2c_new_slave_device(&cfg, &slave_handle);
  if (err != ESP_OK) {
    Serial.printf("i2c_new_slave_device FAILED: 0x%x\n", err);
    return;
  }

  i2c_slave_event_callbacks_t cbs = {};
  cbs.on_recv_done = recv_done_cb;
  err = i2c_slave_register_event_callbacks(slave_handle, &cbs, NULL);
  if (err != ESP_OK) {
    Serial.printf("register_callbacks FAILED: 0x%x\n", err);
    return;
  }

  // Pre-load TX buffer so master can read our address immediately
  uint8_t addr_byte = MY_ADDRESS;
  i2c_slave_transmit(slave_handle, &addr_byte, 1, 5000);

  // Queue first receive job (1 byte from master)
  err = i2c_slave_receive(slave_handle, rx_buf, 1);
  if (err != ESP_OK) {
    Serial.printf("i2c_slave_receive FAILED: 0x%x\n", err);
    return;
  }

  Serial.printf("I2C Slave 1 ready at address 0x%02X\n", MY_ADDRESS);
}

void loop() {
  if (newData) {
    newData = false;
    Serial.printf("[Slave 0x%02X] Received: %d\n", MY_ADDRESS, lastReceived);

    // Reload RX buffer for next receive
    i2c_slave_receive(slave_handle, rx_buf, 1);

    // Reload TX buffer with address for next master read
    uint8_t addr_byte = MY_ADDRESS;
    i2c_slave_transmit(slave_handle, &addr_byte, 1, 5000);
  }
}
