// current code which is not working for usb

/*******************************************************************************
  MPLAB Harmony Application Source File

  Company:
    Microchip Technology Inc.

  File Name:
    app.c

  Summary:
    This file contains the source code for the MPLAB Harmony application.

  Description:
    This file contains the source code for the MPLAB Harmony application.  It
    implements the logic of the application's state machine and it may call
    API routines of other MPLAB Harmony modules in the system, such as drivers,
    system services, and middleware.  However, it does not call any of the
    system interfaces (such as the "Initialize" and "Tasks" functions) of any of
    the modules in the system or make any assumptions about when those functions
    are called.  That is the responsibility of the configuration-specific system
    files.
 *******************************************************************************/

// DOM-IGNORE-BEGIN
/*******************************************************************************
Copyright (c) 2013-2014 released Microchip Technology Inc.  All rights reserved.

Microchip licenses to you the right to use, modify, copy and distribute
Software only when embedded on a Microchip microcontroller or digital signal
controller that is integrated into your product or third party product
(pursuant to the sublicense terms in the accompanying license agreement).

You should refer to the license agreement accompanying this Software for
additional information regarding your rights and obligations.

SOFTWARE AND DOCUMENTATION ARE PROVIDED "AS IS" WITHOUT WARRANTY OF ANY KIND,
EITHER EXPRESS OR IMPLIED, INCLUDING WITHOUT LIMITATION, ANY WARRANTY OF
MERCHANTABILITY, TITLE, NON-INFRINGEMENT AND FITNESS FOR A PARTICULAR PURPOSE.
IN NO EVENT SHALL MICROCHIP OR ITS LICENSORS BE LIABLE OR OBLIGATED UNDER
CONTRACT, NEGLIGENCE, STRICT LIABILITY, CONTRIBUTION, BREACH OF WARRANTY, OR
OTHER LEGAL EQUITABLE THEORY ANY DIRECT OR INDIRECT DAMAGES OR EXPENSES
INCLUDING BUT NOT LIMITED TO ANY INCIDENTAL, SPECIAL, INDIRECT, PUNITIVE OR
CONSEQUENTIAL DAMAGES, LOST PROFITS OR LOST DATA, COST OF PROCUREMENT OF
SUBSTITUTE GOODS, TECHNOLOGY, SERVICES, OR ANY CLAIMS BY THIRD PARTIES
(INCLUDING BUT NOT LIMITED TO ANY DEFENSE THEREOF), OR OTHER SIMILAR COSTS.
 *******************************************************************************/
// DOM-IGNORE-END

// *****************************************************************************
// *****************************************************************************
// Section: Included Files
// *****************************************************************************
// *****************************************************************************

#include "app.h"
#include <log.h>
#include <string.h>

// *****************************************************************************
// *****************************************************************************
// Section: Global Data Definitions
// *****************************************************************************
// *****************************************************************************

// *****************************************************************************
/* Application Data

  Summary:
    Holds application data

  Description:
    This structure holds the application's data.

  Remarks:
    This structure should be initialized by the APP_Initialize function.

    Application strings and buffers are be defined outside this structure.
*/

APP_DATA appData USB_ALIGN;

/* This is the string that will written to the file */
USB_ALIGN uint8_t writeData[14] = "GOOD_Morning";

// *****************************************************************************
// *****************************************************************************
// Section: Application Callback Functions
// *****************************************************************************
// *****************************************************************************

/* TODO:  Add any necessary callback functions.
 */

// *****************************************************************************
// *****************************************************************************
// Section: Application Local Functions
// *****************************************************************************
// *****************************************************************************

// *****************************************************************************
// *****************************************************************************
// Section: Application Initialization and State Machine Functions
// *****************************************************************************
// *****************************************************************************

/*******************************************************************************
  Function:
    void APP_Initialize ( void )

  Remarks:
    See prototype in app.h.
 */

#define SDCARD_MOUNT_NAME "/mnt/myDrive2"
#define SDCARD_DEV_NAME "/dev/mmcblka1"
#define SDCARD_FILE_NAME "sdlog.csv"
#define SDCARD_DIR_NAME "Dir1"
#define USB_MOUNT_NAME "/mnt/myDrive1"
#define USB_FILE_NAME "usbdata.csv"
#define MAX_PATH_LENGTH 256
#define COPY_BUFFER_SIZE 512
#define DS3231_REG_SECONDS_APP 0x00
#define DS3231_ADDR_APP 0x68
#define SERIAL_NUMBER_FILE_PATH "Dir1/SERIAL_NUMBER.TXT"

extern volatile uint32_t serialNo;
extern volatile bool logEventFlag;
uint8_t regAddr = 0x68;
uint16_t filed_copied = 0;
volatile uint32_t UART_Serial = 1;
volatile bool Heading_Attached = false;

extern void delay_ms(uint32_t ms);

typedef enum {
  USB_LED_IDLE = 0,
  USB_LED_COPYING,
  USB_LED_SUCCESS,
  USB_LED_FAIL
} USB_LED_STATUS;

static USB_LED_STATUS usbLedStatus = USB_LED_IDLE;
static uint32_t usbLedLastTick = 0;

static void UpdateUSBStatusLED(void) {
  uint32_t now = SYS_TIME_CounterGet();
  if (usbLedStatus == USB_LED_COPYING) {
    /* Normal blink (250 ms) while USB is inserted and data copy is in progress */
    if ((now - usbLedLastTick) >= SYS_TIME_MSToCount(250)) {
      PORT_PinToggle(PORT_PIN_PB09);
      usbLedLastTick = now;
    }
  } else if (usbLedStatus == USB_LED_FAIL) {
    /* Fast blink (80 ms) on data copy failure */
    if ((now - usbLedLastTick) >= SYS_TIME_MSToCount(80)) {
      PORT_PinToggle(PORT_PIN_PB09);
      usbLedLastTick = now;
    }
  } else if (usbLedStatus == USB_LED_SUCCESS) {
    /* Active-LOW: PinClear keeps LED glowing continuously ON on copy success */
    PORT_PinClear(PORT_PIN_PB09);
  }
}

void APP_Initialize(void) {
  appData.state = APP_START;
  appData.deviceIsConnected = false;
  printf("I am APP_Initialize \r\n");
}

uint8_t BCDToDecAPP(uint8_t val) { return ((val >> 4) * 10) + (val & 0x0F); }

void GetTimestamp(char *timestamp) {
  uint8_t temp_rtc_buffer[7];
  if (I2C_WriteRead(DS3231_ADDR_APP, DS3231_REG_SECONDS_APP, temp_rtc_buffer,
                    7)) {
    sprintf(timestamp, "%02d:%02d:%02d %02d-%02d-20%02d",
            BCDToDecAPP(temp_rtc_buffer[2]), // Hours
            BCDToDecAPP(temp_rtc_buffer[1]), // Minutes
            BCDToDecAPP(temp_rtc_buffer[0]), // Seconds
            BCDToDecAPP(temp_rtc_buffer[4]), // Date
            BCDToDecAPP(temp_rtc_buffer[5]), // Month
            BCDToDecAPP(temp_rtc_buffer[6])  // Year
    );
    printf("Timestamp: %02d:%02d:%02d %02d-%02d-20%02d, Edit in Excel to see "
           "full Timestamp\r\n",
           BCDToDecAPP(temp_rtc_buffer[2]), // Hours
           BCDToDecAPP(temp_rtc_buffer[1]), // Minutes
           BCDToDecAPP(temp_rtc_buffer[0]), // Seconds
           BCDToDecAPP(temp_rtc_buffer[4]), // Date
           BCDToDecAPP(temp_rtc_buffer[5]), // Month
           BCDToDecAPP(temp_rtc_buffer[6])  // Year
    );
  } else {
    sprintf(timestamp, "RTC Read Fail!");
  }
}

void USART_SendString_APP(const char *str) {
  SERCOM3_USART_Write((void *)str, strlen(str));
  while (!SERCOM3_USART_TransmitComplete())
    ;
}

uint32_t ReadSerialNumberFromFile(void) {
  uint32_t serialNoTEMP1 = 0;
  char serialBuffer[20] = {0};

  SYS_FS_HANDLE serialFile =
      SYS_FS_FileOpen(SERIAL_NUMBER_FILE_PATH, SYS_FS_FILE_OPEN_READ);
  if (serialFile != SYS_FS_HANDLE_INVALID) {
    SYS_FS_FileRead(serialFile, serialBuffer, sizeof(serialBuffer) - 1);
    SYS_FS_FileClose(serialFile);

    serialNoTEMP1 = atoi(serialBuffer);
  }

  return serialNoTEMP1;
}

bool WriteSerialNumberToFile(uint32_t serialNoTEMP) {
  char serialBuffer[20];
  snprintf(serialBuffer, sizeof(serialBuffer), "%lu", serialNoTEMP);

  SYS_FS_HANDLE serialFile =
      SYS_FS_FileOpen(SERIAL_NUMBER_FILE_PATH, SYS_FS_FILE_OPEN_WRITE);
  if (serialFile == SYS_FS_HANDLE_INVALID) {
    return false;
  }

  SYS_FS_FileWrite(serialFile, serialBuffer, strlen(serialBuffer));
  SYS_FS_FileClose(serialFile);

  return true;
}

void ProcessLogBuffer(void) {

#define MAX_SERIAL_NUMBER 10000

  if (uart_data_for_logging_available) {
    char logEntry[400];
    char timestampUART[30] = {0};
    char serialBuffer[20] = {0};
    char lineBuffer[260]; // Buffer for reading one line (256 + some margin)
    bool headingFound = false;
    bool entryFound = false;
    uint32_t targetLinePos = 0;
    uint32_t targetLineLength = 0;
    uint32_t serial = 0;

    serial = ReadSerialNumberFromFile();
    if (serial == 0) {
      serial = 1;
    } else {
      serial++;
      if (serial > MAX_SERIAL_NUMBER) {
        serial = 1; // Reset to 1 when exceeding limit
      }
    }

    if (!WriteSerialNumberToFile(serial)) {
      USART_SendString_APP("Error: Failed to update serial number!\r\n");
      return;
    }

    sprintf(serialBuffer, "%ld", serial);
    uint8_t temp_rtc_buffer[8];
    if (I2C_WriteRead(DS3231_ADDR_APP, DS3231_REG_SECONDS_APP, temp_rtc_buffer,
                      7)) {
      sprintf(timestampUART, "%02d:%02d:%02d %02d-%02d-20%02d",
              BCDToDecAPP(temp_rtc_buffer[2]), // Hours
              BCDToDecAPP(temp_rtc_buffer[1]), // Minutes
              BCDToDecAPP(temp_rtc_buffer[0]), // Seconds
              BCDToDecAPP(temp_rtc_buffer[4]), // Date
              BCDToDecAPP(temp_rtc_buffer[5]), // Month
              BCDToDecAPP(temp_rtc_buffer[6])  // Year
      );
      printf("Timestamp: %02d:%02d:%02d %02d-%02d-20%02d\r\n",
             BCDToDecAPP(temp_rtc_buffer[2]), // Hours
             BCDToDecAPP(temp_rtc_buffer[1]), // Minutes
             BCDToDecAPP(temp_rtc_buffer[0]), // Seconds
             BCDToDecAPP(temp_rtc_buffer[4]), // Date
             BCDToDecAPP(temp_rtc_buffer[5]), // Month
             BCDToDecAPP(temp_rtc_buffer[6])  // Year
      );
    }

    char *uartMessage = uart_log_data_buffer;

    SYS_FS_HANDLE readFile = SYS_FS_FileOpen(
        SDCARD_DIR_NAME "/" SDCARD_FILE_NAME, SYS_FS_FILE_OPEN_READ);
    if (readFile != SYS_FS_HANDLE_INVALID) {
      char searchPattern[25];
      sprintf(searchPattern, "%ld,", serial);
      uint32_t currentPos = 0;
      bool skipFirstLine = false;

      if (SYS_FS_FileRead(readFile, lineBuffer, sizeof(lineBuffer) - 1) > 0) {
        if (strstr(lineBuffer, "S.NO,DATE AND TIME") != NULL) {
          headingFound = true;
          skipFirstLine = true;
        }
      }

      if (headingFound) {
        SYS_FS_FileSeek(readFile, 0, SYS_FS_SEEK_SET);
        currentPos = 0;

        bool firstLine = true;
        while (1) {
          uint32_t lineStartPos = currentPos;
          int i = 0;
          char c;

          while (i < (sizeof(lineBuffer) - 1)) {
            if (SYS_FS_FileRead(readFile, &c, 1) != 1) {
              if (i > 0) {
                lineBuffer[i] = '\0';
                currentPos += i;
              } else {
                goto search_complete;
              }
              break;
            }

            currentPos++;
            lineBuffer[i++] = c;

            if (c == '\n') {
              lineBuffer[i] = '\0';
              break;
            }
          }

          if (i == 0)
            break;

          if (firstLine && skipFirstLine) {
            firstLine = false;
            continue;
          }
          firstLine = false;

          if (strstr(lineBuffer, searchPattern) == lineBuffer) {
            entryFound = true;
            targetLinePos = lineStartPos;
            targetLineLength = i;
            break;
          }
        }
      }

    search_complete:
      SYS_FS_FileClose(readFile);
    }

    int requiredLength = strlen(serialBuffer) + strlen(timestampUART) +
                         strlen(uartMessage) + 5; // +5 for commas, \r\n, null
    if (requiredLength > sizeof(logEntry)) {
      USART_SendString_APP("Error: Log entry too long!\r\n");
      memset(uart_log_data_buffer, 0, sizeof(uart_log_data_buffer));
      return;
    }

    snprintf(logEntry, sizeof(logEntry), "%s,%s,%.*s\r\n", serialBuffer,
             timestampUART,
             (int)(sizeof(logEntry) - strlen(serialBuffer) -
                   strlen(timestampUART) - 10),
             uartMessage);

    if (entryFound) {

      SYS_FS_HANDLE origFile = SYS_FS_FileOpen(
          SDCARD_DIR_NAME "/" SDCARD_FILE_NAME, SYS_FS_FILE_OPEN_READ);
      SYS_FS_HANDLE tempFile = SYS_FS_FileOpen(SDCARD_DIR_NAME "/temp.csv",
                                               SYS_FS_FILE_OPEN_WRITE_PLUS);

      if (origFile != SYS_FS_HANDLE_INVALID &&
          tempFile != SYS_FS_HANDLE_INVALID) {
        uint32_t currentPos = 0;
        char copyBuffer[64];

        while (currentPos < targetLinePos) {
          uint32_t remaining = targetLinePos - currentPos;
          uint32_t toRead =
              (remaining < sizeof(copyBuffer)) ? remaining : sizeof(copyBuffer);

          int32_t bytesRead = SYS_FS_FileRead(origFile, copyBuffer, toRead);
          if (bytesRead <= 0)
            break;

          SYS_FS_FileWrite(tempFile, copyBuffer, bytesRead);
          currentPos += bytesRead;
        }

        SYS_FS_FileWrite(tempFile, logEntry, strlen(logEntry));

        SYS_FS_FileSeek(origFile, targetLinePos + targetLineLength,
                        SYS_FS_SEEK_SET);

        int32_t bytesRead;
        while ((bytesRead = SYS_FS_FileRead(origFile, copyBuffer,
                                            sizeof(copyBuffer))) > 0) {
          SYS_FS_FileWrite(tempFile, copyBuffer, bytesRead);
        }

        SYS_FS_FileClose(origFile);
        SYS_FS_FileClose(tempFile);

        if (SYS_FS_FileDirectoryRemove(SDCARD_DIR_NAME "/" SDCARD_FILE_NAME) ==
            SYS_FS_RES_SUCCESS) {
          SYS_FS_HANDLE tempRead = SYS_FS_FileOpen(SDCARD_DIR_NAME "/temp.csv",
                                                   SYS_FS_FILE_OPEN_READ);
          SYS_FS_HANDLE newFile =
              SYS_FS_FileOpen(SDCARD_DIR_NAME "/" SDCARD_FILE_NAME,
                              SYS_FS_FILE_OPEN_WRITE_PLUS);

          if (tempRead != SYS_FS_HANDLE_INVALID &&
              newFile != SYS_FS_HANDLE_INVALID) {
            while ((bytesRead = SYS_FS_FileRead(tempRead, copyBuffer,
                                                sizeof(copyBuffer))) > 0) {
              SYS_FS_FileWrite(newFile, copyBuffer, bytesRead);
            }
            SYS_FS_FileClose(tempRead);
            SYS_FS_FileClose(newFile);
            SYS_FS_FileDirectoryRemove(SDCARD_DIR_NAME "/temp.csv");

            USART_SendString_APP("UART log entry replaced on SD card. UART "
                                 "Buffer will be flushed\r\n");
          } else {
            if (tempRead != SYS_FS_HANDLE_INVALID)
              SYS_FS_FileClose(tempRead);
            if (newFile != SYS_FS_HANDLE_INVALID)
              SYS_FS_FileClose(newFile);
            USART_SendString_APP(
                "Error: Failed to recreate original file!\r\n");
          }
        } else {
          USART_SendString_APP("Error: Failed to remove original file!\r\n");
        }
      } else {
        if (origFile != SYS_FS_HANDLE_INVALID)
          SYS_FS_FileClose(origFile);
        if (tempFile != SYS_FS_HANDLE_INVALID)
          SYS_FS_FileClose(tempFile);
        USART_SendString_APP(
            "Error: Failed to open files for replacement!\r\n");
      }
    } else {

      SYS_FS_HANDLE logFile = SYS_FS_FileOpen(
          SDCARD_DIR_NAME "/" SDCARD_FILE_NAME, SYS_FS_FILE_OPEN_APPEND_PLUS);
      if (logFile == SYS_FS_HANDLE_INVALID) {
        USART_SendString_APP("Error: Failed to open log file!\r\n");
        return;
      }

      if (!headingFound) {
        char header[] = "S.NO,DATE AND TIME OF ACTIVATION OF SUPRESSION/EVENT, "
                        "TROUBLE/ERROR CODE, MESSAGE ADDRESS ETC\r\n";
        SYS_FS_FileWrite(logFile, header, strlen(header));
        SYS_FS_FileSync(logFile);
      }

      SYS_FS_FileWrite(logFile, logEntry, strlen(logEntry));
      SYS_FS_FileSync(logFile);
      SYS_FS_FileClose(logFile);
      USART_SendString_APP(
          "UART log written to SD card. UART Buffer will be flushed\r\n");
    }

    memset(uart_log_data_buffer, 0, sizeof(uart_log_data_buffer));
  }
}

USB_HOST_EVENT_RESPONSE APP_USBHostEventHandler(USB_HOST_EVENT event,
                                                void *eventData,
                                                uintptr_t context) {
  switch (event) {
  case USB_HOST_EVENT_DEVICE_UNSUPPORTED:
    break;
  default:
    break;
  }

  return (USB_HOST_EVENT_RESPONSE_NONE);
}

void APP_SYSFSEventHandler(SYS_FS_EVENT event, void *eventData,
                           uintptr_t context) {
  const char *mountName = (const char *)eventData;

  switch (event) {
  case SYS_FS_EVENT_MOUNT:
    if (mountName != NULL && strcmp(mountName, USB_MOUNT_NAME) == 0) {
      appData.deviceIsConnected = true;
      usbLedStatus = USB_LED_COPYING;
      usbLedLastTick = SYS_TIME_CounterGet();
      printf("USB Device IS connected\r\n");
    }
    break;

  case SYS_FS_EVENT_UNMOUNT:
    if (mountName != NULL && strcmp(mountName, USB_MOUNT_NAME) == 0) {
      appData.deviceIsConnected = false;
      // Prashant added multiple file copyfunctionlity.
      filed_copied = 0;
      usbLedStatus = USB_LED_IDLE;
      PORT_PinSet(PORT_PIN_PB09);
      printf("USB Device is not connected \r\n");
    }
    break;

  default:
    break;
  }
}
/******************************************************************************
  Function:
    void APP_Tasks ( void )

  Remarks:
    See prototype in app.h.
 */

void COPY_FROM_SD_TO_USB(void) {
  const char *coachNum = COACH_NUMBER;
  const char *panelID = panel_id;
  char timestampUARTPresent[30];

  GetTimestamp(timestampUARTPresent);
  uint8_t line_buffer[128];
  uint8_t processed_line[128];
  uint8_t header_buffer[256];
  size_t bytesRead;
  long file_size, current_pos, first_line_end;
  int line_start, line_end;
  bool found_line;
  unsigned int serial_number = 1;

  if (appData.fileHandle != SYS_FS_HANDLE_INVALID) {
    SYS_FS_FileClose(appData.fileHandle);
    appData.fileHandle = SYS_FS_HANDLE_INVALID;
  }

  usbLedStatus = USB_LED_COPYING;

  // Open SD file using full mount path
  SYS_FS_HANDLE sdFileHandle = SYS_FS_FileOpen(
      SDCARD_MOUNT_NAME "/" SDCARD_DIR_NAME "/" SDCARD_FILE_NAME,
      SYS_FS_FILE_OPEN_READ);
  if (sdFileHandle == SYS_FS_HANDLE_INVALID) {
    printf("Error: Unable to open SD file!\r\n");
    usbLedStatus = USB_LED_FAIL;
    filed_copied = 1;
    return;
  }

  SYS_FS_FileSeek(sdFileHandle, 0, SYS_FS_SEEK_END);
  file_size = SYS_FS_FileTell(sdFileHandle);
  if (file_size <= 0) {
    printf("Error: SD file is empty!\r\n");
    SYS_FS_FileClose(sdFileHandle);
    usbLedStatus = USB_LED_FAIL;
    filed_copied = 1;
    return;
  }

  // Find end of first line (header)
  first_line_end = 0;
  while (first_line_end < file_size) {
    uint8_t ch;
    SYS_FS_FileSeek(sdFileHandle, first_line_end, SYS_FS_SEEK_SET);
    if (SYS_FS_FileRead(sdFileHandle, &ch, 1) == 1) {
      if (ch == '\n' || ch == '\r')
        break;
      first_line_end++;
    } else
      break;
  }

  // Read header line
  SYS_FS_FileSeek(sdFileHandle, 0, SYS_FS_SEEK_SET);
  size_t header_len =
      SYS_FS_FileRead(sdFileHandle, header_buffer,
                      (first_line_end > 255) ? 255 : first_line_end);
  header_buffer[header_len] = '\0';

  // Open USB file (overwrite mode)
  SYS_FS_HANDLE usbFileHandle = SYS_FS_FileOpen(
      USB_MOUNT_NAME "/" USB_FILE_NAME, SYS_FS_FILE_OPEN_WRITE_PLUS);
  if (usbFileHandle == SYS_FS_HANDLE_INVALID) {
    printf("Error: Unable to open USB file!\r\n");
    SYS_FS_FileClose(sdFileHandle);
    usbLedStatus = USB_LED_FAIL;
    filed_copied = 1;
    return;
  }

  PORT_PinClear(PORT_PIN_PB09);

  // Format and write extended header
  char coachNumModified[100];
  strncpy(coachNumModified, coachNum, sizeof(coachNumModified) - 1);
  coachNumModified[sizeof(coachNumModified) - 1] = '\0';
  size_t len = strlen(coachNumModified);
  if (len > 0)
    coachNumModified[len - 1] = '\0'; // Optional, based on your data format

  char extendedHeader[450];
  snprintf(extendedHeader, sizeof(extendedHeader),
           "COACH NUMBER,%s\r\nPANEL NUMBER,%s\r\nTIME OF DATA "
           "DOWNLOAD,%s\r\n%s\r\n",
           coachNumModified, panelID, timestampUARTPresent, header_buffer);

  SYS_FS_FileWrite(usbFileHandle, extendedHeader, strlen(extendedHeader));

  // Process data lines in reverse
  current_pos = file_size - 1;
  long data_start_pos = first_line_end;

  while (current_pos >= data_start_pos) {
    line_end = current_pos;
    found_line = false;

    // Search backwards for newline
    while (current_pos >= data_start_pos) {
      SYS_FS_FileSeek(sdFileHandle, current_pos, SYS_FS_SEEK_SET);
      uint8_t ch;
      if (SYS_FS_FileRead(sdFileHandle, &ch, 1) == 1) {
        if (ch == '\n' || ch == '\r') {
          line_start = current_pos + 1;
          found_line = true;
          break;
        }
      }
      current_pos--;
    }

    if (!found_line) {
      line_start = data_start_pos;
    }

    int line_length = line_end - line_start + 1;
    if (line_length > 127)
      line_length = 127;
    if (line_length <= 0) {
      current_pos--;
      continue;
    }

    SYS_FS_FileSeek(sdFileHandle, line_start, SYS_FS_SEEK_SET);
    bytesRead = SYS_FS_FileRead(sdFileHandle, line_buffer, line_length);

    if (bytesRead > 0) {
      // Strip trailing newline characters
      while (bytesRead > 0 && (line_buffer[bytesRead - 1] == '\r' ||
                               line_buffer[bytesRead - 1] == '\n'))
        bytesRead--;

      line_buffer[bytesRead] = '\0'; // Null terminate the line

      // Find the first comma (end of old serial number)
      char *comma_pos = strchr((char *)line_buffer, ',');

      if (comma_pos != NULL) {
        comma_pos++; // Move past the comma to get the rest of the line

        // Format new line with new serial number + remaining CSV fields
        if (serial_number > 10000) {
          serial_number = 1;
        }
        int processed_length =
            snprintf((char *)processed_line, sizeof(processed_line), "%u,%s\n",
                     serial_number, comma_pos);

        if (processed_length > 0 && processed_length < sizeof(processed_line)) {
          SYS_FS_FileWrite(usbFileHandle, processed_line, processed_length);
          serial_number++;
        }
      } else {
        // If no comma is found, write the line as-is (optional handling)
        int processed_length =
            snprintf((char *)processed_line, sizeof(processed_line), "%u,%s\n",
                     serial_number, line_buffer);
        SYS_FS_FileWrite(usbFileHandle, processed_line, processed_length);
        serial_number++;
      }
    }

    current_pos = line_start - 2;
    UpdateUSBStatusLED();
  }
  // Prashant Added USB fie sync
  SYS_FS_FileSync(usbFileHandle);
  // Prashant Added USB fie sync

  SYS_FS_FileClose(usbFileHandle);
  SYS_FS_FileClose(sdFileHandle);

  usbLedStatus = USB_LED_SUCCESS;
  PORT_PinClear(PORT_PIN_PB09);

  printf("USB file closed successfully.\r\n");
  printf("File successfully copied from SD to USB in reverse order!\r\n");
  filed_copied = 1;
}

void APP_Tasks(void) {
  UpdateUSBStatusLED();

  switch (appData.state) {
  case APP_START:

    /* Set the event handler and enable the bus */
    SYS_FS_EventHandlerSet((void *)APP_SYSFSEventHandler, (uintptr_t)NULL);
    USB_HOST_EventHandlerSet(APP_USBHostEventHandler, 0);
    USB_HOST_BusEnable(USB_HOST_BUS_ALL);
    appData.state = APP_MOUNT_DISK;
    printf("APP_STATE_BUS_ENABLE \r\n");
    break;

  case APP_MOUNT_DISK:

    if (SYS_FS_Mount(SDCARD_DEV_NAME, SDCARD_MOUNT_NAME, FAT, 0, NULL) ==
        SYS_FS_RES_FAILURE) {
      appData.state = APP_UNMOUNT_DISK;
    } else {
      appData.state = APP_SET_CURRENT_DRIVE;
      printf("APP_disk_is_Mount \r\n");
    }
    break;
  case APP_UNMOUNT_DISK:
    if (SYS_FS_Unmount(SDCARD_MOUNT_NAME) == SYS_FS_RES_FAILURE) {
      appData.state = APP_UNMOUNT_DISK;
      //   printf("i am in unmount stage  \r\n ");
    } else {
      appData.state = APP_MOUNT_DISK_AGAIN;
    }
    break;
  case APP_MOUNT_DISK_AGAIN:
    printf("APP_Mount_Disk_AGIN : \r\n");

    if (SYS_FS_Mount(SDCARD_DEV_NAME, SDCARD_MOUNT_NAME, FAT, 0, NULL) ==
        SYS_FS_RES_FAILURE) {
      appData.state = APP_MOUNT_DISK_AGAIN;
    } else {
      appData.state = APP_SET_CURRENT_DRIVE;
    }
  case APP_SET_CURRENT_DRIVE:
    printf("APP_SET_CURRENT_DRIVE : \r\n");
    if (SYS_FS_CurrentDriveSet(SDCARD_MOUNT_NAME) == SYS_FS_RES_FAILURE) {
      appData.state = APP_CREATE_DIRECTORY;
    } else {
      appData.state = APP_CREATE_DIRECTORY;
    }
  case APP_CREATE_DIRECTORY:
    printf("APP_CREATE_DIRECTORY : \r\n");

    if (SYS_FS_DirectoryMake(SDCARD_DIR_NAME) == SYS_FS_RES_FAILURE) {
      appData.state = APP_OPEN_THE_FILE_SD;
    } else {
      appData.state = APP_OPEN_THE_FILE_SD;
    }

  case APP_OPEN_THE_FILE_SD:
    printf("APP_OPEN_THE_FILE_In_SD \r\n");
    appData.state = APP_WRITE_TO_FILE_SD;
    break;
  case APP_WRITE_TO_FILE_SD:
    if (logEventFlag) {
      printf("Flag detected\r\n");
      logEventFlag = false;

      ProcessLogBuffer();
      printf("File successfully written to SD card\r\n");
    }
    if (appData.deviceIsConnected && (filed_copied == 0)) {
      appData.state = APP_STATE_USB_DEVICE_CONNECTED;
      printf("APP_STATE_USB_DEVICE_CONNECTED \r\n");
      break;
    }
    // PrashantBugfixUSBnotconnected Error               appData.state =
    // APP_STATE_USB_DEVICE_CONNECTED;
    break;

  case APP_STATE_USB_DEVICE_CONNECTED:
    appData.state = APP_STATE_OPEN_FILE_USB;
    break;

  case APP_STATE_OPEN_FILE_USB:
    printf("APP_STATE_OPEN_FILE_USB\r\n");
    printf("Opening USB file: %s/%s\r\n", USB_MOUNT_NAME, USB_FILE_NAME);
    appData.fileHandle = SYS_FS_FileOpen(USB_MOUNT_NAME "/" USB_FILE_NAME,
                                         (SYS_FS_FILE_OPEN_APPEND_PLUS));
    if (appData.fileHandle == SYS_FS_HANDLE_INVALID) {
      /* Could not open the file. Error out*/
      int errorCode = SYS_FS_Error();
      printf("ERROR: Unable to open USB file! SYS_FS Error Code: %d\r\n",
             errorCode);
      appData.state = APP_STATE_ERROR_USB;

    } else {
      /* File opened successfully. Write to file */
      printf("USB file opened successfully\r\n");
      appData.state = APP_STATE_WRITE_TO_FILE_USB;
    }
    break;

  case APP_STATE_WRITE_TO_FILE_USB:

    if (filed_copied == 0) {
      COPY_FROM_SD_TO_USB();
      printf("APP_STATE_WRITE_TO_FILE_USB\r\n");
      // Prashant added unlimited copyto usb
      appData.state = APP_STATE_CLOSE_FILE_USB;
      printf("USB unplug to copy again\r\n");
      // Prashant added unlimited copyto usb
    }

    break;
  case APP_STATE_CLOSE_FILE_USB:
    printf("APP_STATE_CLOSE_FILE_USB \r\n");
    if (appData.fileHandle != SYS_FS_HANDLE_INVALID) {
      SYS_FS_FileClose(appData.fileHandle);
      appData.fileHandle = SYS_FS_HANDLE_INVALID;
    }
    LED1_On();
    appData.state = APP_STATE_IDLE;
    break;
  case APP_STATE_CLOSE_FILE_SD:
    printf("APP_STATE_CLOSE_FILE_SD \r\n");
    if (appData.fileHandle != SYS_FS_HANDLE_INVALID) {
      SYS_FS_FileClose(appData.fileHandle);
      appData.fileHandle = SYS_FS_HANDLE_INVALID;
    }
    appData.state = APP_STATE_IDLE;
    break;

  case APP_STATE_IDLE:
    appData.state = APP_WRITE_TO_FILE_SD;
    break;
  case APP_STATE_ERROR_USB:
    // printf("APP_STATE_ERROR_USB\r\n");
    usbLedStatus = USB_LED_FAIL;
    SYS_FS_Unmount(USB_MOUNT_NAME);
    appData.deviceIsConnected = false;
    appData.state = APP_WRITE_TO_FILE_SD;
    break;
  case APP_STATE_ERROR_SD:

    break;
  default:
    break;
  }
}
