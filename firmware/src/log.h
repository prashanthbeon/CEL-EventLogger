/* ************************************************************************** */
/** Log System Header File

  @Company
    Your Company Name

  @File Name
    log.h

  @Summary
    Header file for logging system.

  @Description
    Defines the LogEntry structure and declares the log buffer for logging events.
 */
/* ************************************************************************** */

#ifndef _LOG_H    /* Guard against multiple inclusion */
#define _LOG_H

/* ************************************************************************** */
/* ************************************************************************** */
/* Section: Included Files                                                    */
/* ************************************************************************** */
/* ************************************************************************** */

#include <stdint.h>

/* Provide C++ Compatibility */
#ifdef __cplusplus
extern "C" {
#endif

/* ************************************************************************** */
/* ************************************************************************** */
/* Section: Constants                                                         */
/* ************************************************************************** */
/* ************************************************************************** */

#define LOG_BUFFER_SIZE 100  // Define the size of the log buffer
# define MAX_PANEL_ID_LENGTH 6
extern char panel_id[7];
extern char COACH_NUMBER[10];

/*  uart data logging declarations  */
extern volatile bool uart_data_for_logging_available;
#define UART_BUFFER_SIZE 256
extern char uart_log_data_buffer[UART_BUFFER_SIZE];  

/* ************************************************************************** */
/* ************************************************************************** */
/* Section: Data Types                                                        */
/* ************************************************************************** */
/* ************************************************************************** */

/**
  @Summary
    Structure to hold log entry details.

  @Description
    Contains information such as serial number, pin states, timestamp, event code,
    and event message for logging events in the system.
 */
typedef struct
{
    uint32_t serialNo;       /**< Unique serial number for the log entry */
    uint32_t pinStates;      /**< Pin states recorded during the event */
    char timestamp[21];      /**< Timestamp of the event */
    char eventCode[10];      /**< Event code representing the event type */
    char eventMessage[100];
    char panelID[6];
    char coachNumber[11];/**< Description of the event */
} LogEntry;
/* ************************************************************************** */
/* ************************************************************************** */
/* Section: Global Variables                                                  */
/* ************************************************************************** */
/* ************************************************************************** */

extern volatile LogEntry logBuffer[LOG_BUFFER_SIZE];/**< Log buffer array */
extern uint8_t rtcData[7];

/* Provide C++ Compatibility */
#ifdef __cplusplus
}
#endif

#endif /* _LOG_H */

/* *****************************************************************************
 End of File
 */
