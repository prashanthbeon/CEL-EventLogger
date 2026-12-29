/**************************************************************************************************************************************************

@Description            Sanrok UART DataLogger on ATSAMD21J18A

**************************************************************************************************************************************************/

/***************************************************************Schematic and Other Details*******************************************************

UART Configuration Commands

* #READ.DATA                           -   CONSTANT ALL STRING
* #1234567COACH1234567891              -   #1234567COACH (CONSTANT PART)
* #1234567PANEL123456                  -   #1234567PANEL (CONSTANT PART)
* #1234567DATE24-04-2025_10:39:32      -   #1234567DATE (CONSTANT PART)

No Timeout in UART Configuration

*************************************************************************************************************************************************/

#include <stdio.h>
#include <stddef.h>
#include <stdbool.h>
#include <stdlib.h>
#include "definitions.h"
#include <string.h>
#include "log.h"
#include <ctype.h>
#include <stdint.h>
#include <time.h>

/*---------------------------------------------------------------------------------------------------------*/
/* Global variables and Declarations                                                                                         */
/*---------------------------------------------------------------------------------------------------------*/

#define DS3231_REG_MINUTES              0x01
#define DS3231_REG_HOURS                0x02
#define DS3231_REG_DAY                  0x03
#define DS3231_REG_DATE                 0x04
#define DS3231_REG_MONTH                0x05
#define DS3231_REG_YEAR                 0x06
#define DS3231_REG_SECONDS              0x00
#define RTC_LENGTH                      19
#define DS3231_ADDR                     0x68
#define KEY                             "1234567"
#define FLASH_ADDR_10_DIGIT             0x30D40
#define FLASH_ADDR_6_DIGIT              0x31510
#define SDA_PIN                         PORT_PA08  
#define SCL_PIN                         PORT_PA09  
 
typedef enum
{
    APP_STATE_I2C_INIT,
    APP_STATE_CHECK_RTC_ACK,
    APP_STATE_READ_TIME,
    APP_STATE_ERROR1,
    APP_STATE_SET_TIME
} APP_STATES1;

volatile uint32_t serialNo = 1;
APP_STATES1 state = APP_STATE_I2C_INIT;
volatile bool i2cTransferDone = false;
uint8_t rtcData[7];  

/*  Data Logging Buffers   */
char uart_log_data_buffer[UART_BUFFER_SIZE];                                    
static int uart_data_index = 0;                                                 
volatile bool uart_data_for_logging_available = false;

/*  Configuration Declarations */
volatile bool logEventFlag              = false;
char rtc_time[RTC_LENGTH + 1]           = "";
char panel_id[7]                        = "";
char COACH_NUMBER[10]                   = "";
const char rtc_command_prefix[]         = "#1234567DATE";
const size_t rtc_command_prefix_len = sizeof(rtc_command_prefix) - 1; 

/*---------------------------------------------------------------------------------------------------------*/
/* Function Prototypes                                                                                          */
/*---------------------------------------------------------------------------------------------------------*/

/*  Common Prototypes  */
void delay_ms(uint32_t ms);

/*  RTC Prototypes  */
bool I2C_Write(uint8_t devAddr, uint8_t *data, uint8_t length);
uint8_t BCDToDec(uint8_t val);
uint8_t DecToBCD(uint8_t val);
bool read_SDA(void);
bool read_SCL(void);

/*  EEPROM Prototypes   */
bool Flash_Write10CharString(char *str);
bool Flash_Read10CharString(char *str);
bool Flash_Write6CharString(char *str);
bool Flash_Read6CharString(char *str);

/*  UART Data Processing Prototypes   */
void USART_SendString(const char* str);
void USART0_SendString(const char* str);
void ProcessUSARTbuffer(void);
void UpdateRTCFromUserInputNew0(const char* dateTimeStr);
__attribute__((noreturn)) void UART_Config_Ring_Buffer0(void);

/*---------------------------------------------------------------------------------------------------------*/
/* Common Functions                                                                                         */
/*---------------------------------------------------------------------------------------------------------*/

void delay_ms(uint32_t ms){
    SYSTICK_DelayMs(100);  
}

/*************************************************************************************************************************/
/* External WDT Feed Functions                                                                                               */
/*************************************************************************************************************************/

void TCC0_Callback_InterruptHandler(uint32_t status, uintptr_t context)
{
    /*  External WDT Feed  */
    PORT_PinSet(PORT_PIN_PB05);
    SYSTICK_DelayUs(1);
    PORT_PinClear(PORT_PIN_PB05);
}

/*---------------------------------------------------------------------------------------------------------*/
/* RTC Functions                                                                                       */
/*---------------------------------------------------------------------------------------------------------*/

extern void I2C_Callback(uintptr_t context){
    i2cTransferDone = true;
}

extern bool I2C_WriteRead(uint8_t devAddr, uint8_t reg, uint8_t *data, uint8_t length){
    while (SERCOM2_I2C_IsBusy());  
    i2cTransferDone = false;
    if (!SERCOM2_I2C_WriteRead(devAddr, &reg, 1, data, length))
        return false;
    while (!i2cTransferDone);  
    return true;
}

bool I2C_Write(uint8_t devAddr, uint8_t *data, uint8_t length){
    while (SERCOM2_I2C_IsBusy());
    i2cTransferDone = false;
    if (!SERCOM2_I2C_Write(devAddr, data, length))
        return false;
    while (!i2cTransferDone);
    return true;
}

uint8_t BCDToDec(uint8_t val) {
    return ((val >> 4) * 10) + (val & 0x0F);
}

bool read_SDA(void) {
    return PORT_PinRead(SDA_PIN);
}

bool read_SCL(void) {
    return PORT_PinRead(SCL_PIN);
}

uint8_t DecToBCD(uint8_t val) {
    return ((val / 10) << 4) | (val % 10);
}

/*---------------------------------------------------------------------------------------------------------*/
/* EEPROM Functions                                                                                       */
/*---------------------------------------------------------------------------------------------------------*/

bool Flash_Write10CharString(char *str){
    uint8_t data[10] = {0xFF};                                                  // NVM page size alignment (e.g., 16 bytes)
    memcpy(data, str, 10);                                                      // Copy exactly 10 characters
    if (!NVMCTRL_RowErase(FLASH_ADDR_10_DIGIT))
        return false;
    while (NVMCTRL_IsBusy());
    if (!NVMCTRL_PageWrite((uint32_t *)data, FLASH_ADDR_10_DIGIT))
        return false;
    while (NVMCTRL_IsBusy());
    return true;
}

bool Flash_Read10CharString(char *str){
    uint8_t data[10] = {0};                                                     // Only read 10 characters
    if (!NVMCTRL_Read((uint32_t *)data, 10, FLASH_ADDR_10_DIGIT))               // 3 words = 12 bytes
        return false;
    memcpy(str, data, 10);
    return true;
}

bool Flash_Write6CharString(char *str){
    uint8_t data[6] = {0xFF};                                                   // Pad to 8 bytes for alignment
    memcpy(data, str, 6);                                                       // Copy 6 characters
    if (!NVMCTRL_RowErase(FLASH_ADDR_6_DIGIT))
        return false;
    while (NVMCTRL_IsBusy());
    if (!NVMCTRL_PageWrite((uint32_t *)data, FLASH_ADDR_6_DIGIT))
        return false;
    while (NVMCTRL_IsBusy());
    return true;
}

bool Flash_Read6CharString(char *str) {
    uint8_t data[6] = {0};
    if (!NVMCTRL_Read((uint32_t *)data, 6, FLASH_ADDR_6_DIGIT))
        return false;
    memcpy(str, data, 6);
    str[6] = '\0';  // Null-terminate
    return true;
}

/*---------------------------------------------------------------------------------------------------------*/
/* UART Data Processing Functions                                                                                       */
/*---------------------------------------------------------------------------------------------------------*/

void USART_SendString(const char* str) {
    SERCOM3_USART_Write((void*)str, strlen(str));
    while (!SERCOM3_USART_TransmitComplete());
}

void USART0_SendString(const char* str) {
    SERCOM0_USART_Write((void*)str, strlen(str));
    while (!SERCOM0_USART_TransmitComplete());
}

void ProcessUSARTbuffer(void){
    
    static bool is_receiving = false;
    uint8_t c;
    size_t bytesRead;

    bytesRead = SERCOM3_USART_ReadCountGet();
    while (bytesRead > 0)
    {
        bytesRead = SERCOM3_USART_Read(&c, 1);

        /* Start delimiter '%' - detects packet start and auto-resynchronizes */
        if (c == '%')
        {
            is_receiving = true;
            uart_data_index = 0;
            memset(uart_log_data_buffer, 0, sizeof(uart_log_data_buffer));
            uart_log_data_buffer[uart_data_index++] = c;
        }
        else if (is_receiving)
        {
            /* End delimiter '$' */
            if (c == '$')
            {
                if (uart_data_index < UART_BUFFER_SIZE - 1)
                {
                    uart_log_data_buffer[uart_data_index++] = c;
                    uart_log_data_buffer[uart_data_index] = '\0';
                    
                    /* Remove '%' and '$' from received string */
                    if (uart_data_index >= 2 && uart_log_data_buffer[0] == '%' && uart_log_data_buffer[uart_data_index - 1] == '$')
                    {
                        /* Shift message contents left to strip leading '%' */
                        memmove(uart_log_data_buffer, uart_log_data_buffer + 1, uart_data_index - 2);
                        /* Null-terminate after stripping trailing '$' */
                        uart_log_data_buffer[uart_data_index - 2] = '\0';
                    }
                    else
                    {
                        USART_SendString("!! Malformed message, missing % or $\r\n");
                    }
                    
                    USART_SendString("\r\nReceived packet: ");
                    USART_SendString(uart_log_data_buffer);
                    USART_SendString("\r\n");
                    
                    uart_data_for_logging_available = true;
                    USART_SendString("Entering Process\r\n");
                    ProcessLogBuffer();
                    USART_SendString("Leaving Process\r\n");
                    uart_data_for_logging_available = false;
                }
                else
                {
                    USART_SendString("!! Buffer overflow. Message too long.\r\n");
                }

                /* Reset for next packet */
                is_receiving = false;
                uart_data_index = 0;
                memset(uart_log_data_buffer, 0, sizeof(uart_log_data_buffer));
            }
            else
            {
                if (uart_data_index < UART_BUFFER_SIZE - 1)
                {
                    uart_log_data_buffer[uart_data_index++] = c;
                }
                else
                {
                    USART_SendString("!! Buffer full. Flushing...\r\n");
                    is_receiving = false;
                    uart_data_index = 0;
                    memset(uart_log_data_buffer, 0, sizeof(uart_log_data_buffer));
                }
            }
        }

        /* Check if there are more bytes to read */
        bytesRead = SERCOM3_USART_ReadCountGet();
    }
}
void UpdateRTCFromUserInputNew0(const char* dateTimeStr)
{
    int dd, mm, yyyy, hh, min, ss;
    
    if (sscanf(dateTimeStr, "%d-%d-%d_%d:%d:%d", &dd, &mm, &yyyy, &hh, &min, &ss) == 6)
    {
        uint8_t timeData[8] = {
            DS3231_REG_SECONDS,
            DecToBCD(ss),
            DecToBCD(min),
            DecToBCD(hh),
            DecToBCD(1),  
            DecToBCD(dd),
            DecToBCD(mm),
            DecToBCD(yyyy - 2000)  
        };

        if (I2C_Write(DS3231_ADDR, timeData, 8))
        {
            USART0_SendString("RTC updated: ");
            USART0_SendString(dateTimeStr);
            USART0_SendString("\r\n");
        }
        else
        {
            USART0_SendString("Failed to update RTC.\r\n");
        }
    }
    else
    {
        USART0_SendString("Error: Invalid date-time format.\r\n");
    }
}

__attribute__((noreturn)) void UART_Config_Ring_Buffer0(void)
{
    static bool is_receiving = false;
    uint8_t receivedByte;
    USART0_SendString("UART Configuration Mode Started (RTC / COACH / PANEL)\r\n");
    delay_ms(100);
    while (1)
    {
        while (SERCOM0_USART_ReadCountGet() > 0)
        {
            SERCOM0_USART_Read(&receivedByte, 1);

            if (!is_receiving)
            {
                if (receivedByte == '#')
                {
                    is_receiving = true;
                    uart_data_index = 0;
                    memset(uart_log_data_buffer, 0, UART_BUFFER_SIZE);
                    uart_log_data_buffer[uart_data_index++] = receivedByte;
                }
                /* Ignore until '#' is received */
            }
            else
            {
                if (uart_data_index < UART_BUFFER_SIZE - 1)
                {
                    uart_log_data_buffer[uart_data_index++] = receivedByte;

                    if (receivedByte == '\n')
                    {
                        uart_log_data_buffer[uart_data_index] = '\0'; // Null-terminate
                        is_receiving = false;

                        // === Trim trailing \r or \n ===
                        int len = strlen((char*)uart_log_data_buffer);
                        while (len > 0 &&
                              (uart_log_data_buffer[len - 1] == '\r' || uart_log_data_buffer[len - 1] == '\n'))
                        {
                            uart_log_data_buffer[--len] = '\0';
                        }

                        // === Parse command ===
                        if (strncmp((char*)uart_log_data_buffer, "#1234567COACH", 13) == 0)
                        {
                            const char* data = (char*)uart_log_data_buffer + 13;
                            if (strlen(data) == 10)
                            {
                                strncpy(COACH_NUMBER, data, 10);
                                Flash_Write10CharString(COACH_NUMBER);
                                USART0_SendString("Coach Number updated: ");
                                USART0_SendString(COACH_NUMBER);
                                USART0_SendString("\r\n");
                            }
                            else
                            {
                                USART0_SendString("Error: Coach Number must be exactly 10 characters.\r\n");
                            }
                        }
                        else if (strncmp((char*)uart_log_data_buffer, "#1234567PANEL", 13) == 0)
                        {
                            const char* data = (char*)uart_log_data_buffer + 13;
                            if (strlen(data) == MAX_PANEL_ID_LENGTH)
                            {
                                strncpy(panel_id, data, MAX_PANEL_ID_LENGTH);
                                Flash_Write6CharString(panel_id);
                                USART0_SendString("Panel ID updated: ");
                                USART0_SendString(panel_id);
                                USART0_SendString("\r\n");
                            }
                            else if (strlen(data) > MAX_PANEL_ID_LENGTH)
                            {
                                USART0_SendString("Error: Panel ID too long! Expected 6 characters.\r\n");
                            }
                            else
                            {
                                USART0_SendString("Error: Panel ID too short! Expected 6 characters.\r\n");
                            }
                        }
                        else if (strncmp((char*)uart_log_data_buffer, "#1234567DATE", 12) == 0)
                        {
                            const char* dateTimeStr = (char*)uart_log_data_buffer + 12;
                            UpdateRTCFromUserInputNew0(dateTimeStr);
                        }

                        // === Reset for next message ===
                        uart_data_index = 0;
                        memset(uart_log_data_buffer, 0, UART_BUFFER_SIZE);
                    }
                }
                else
                {
                    USART0_SendString("!! UART buffer overflow, resetting...\r\n");
                    uart_data_index = 0;
                    memset(uart_log_data_buffer, 0, UART_BUFFER_SIZE);
                    is_receiving = false;
                }
            }
        }
    }
}

/*---------------------------------------------------------------------------------------------------------*/
/* Main Function Start                                                                                            */
/*---------------------------------------------------------------------------------------------------------*/
int main(void)
{
    /*  System Initialization  */
    SYS_Initialize(NULL);
    
    /* Initialize and start watchdog timer  */
    PORT_PinOutputEnable(PORT_PIN_PB05);
    PORT_PinClear(PORT_PIN_PB05);
    
    /* Register callback function for TC3 period interrupt */
    TCC0_TimerCallbackRegister(TCC0_Callback_InterruptHandler, (uintptr_t)0);
    
    /* Start the timer*/
    TCC0_TimerStart();
    
    /*  I2C Initialization  */
    SERCOM2_I2C_Initialize();
    SERCOM2_I2C_CallbackRegister(I2C_Callback, 0);
    printf("SDA: %d, SCL: %d\n",read_SDA(), read_SCL());
    printf("I2C initialized\r\n");
    
    /*  EEPROM Initialization  */
    NVMCTRL_Initialize();
    
    printf("System Initialized\r\n");
    
    /*  I2C Timestamp Printing  */
    if (I2C_WriteRead(DS3231_ADDR, DS3231_REG_SECONDS, rtcData, 7)) {
    printf("RTC Time: %02d:%02d:%02d %02d-%02d-20%02d\n",
           BCDToDec(rtcData[2]),                                // Hours
           BCDToDec(rtcData[1]),                                // Minutes
           BCDToDec(rtcData[0]),                                // Seconds
           BCDToDec(rtcData[4]),                                // Date
           BCDToDec(rtcData[5]),                                // Month
           BCDToDec(rtcData[6])                                 // Year
    );
    } 
    else {
    printf("Failed to read RTC time!\n");
    }
    
    Flash_Read6CharString(panel_id);
    Flash_Read10CharString(COACH_NUMBER);
    
    printf("coach: %s\n",COACH_NUMBER);
    printf("panel: %s\n",panel_id);
    
    /*  Configuration Condition */
    if(SWITCH_AH_PA04_Get()== 0){
        
        UART_Config_Ring_Buffer0();
        
    }
    
    PORT_PinSet(PORT_PIN_PB09);
    
/*---------------------------------------------------------------------------------------------------------*/
/* Main Function Start                                                                                            */
/*---------------------------------------------------------------------------------------------------------*/
while (true)
{
    SYS_Tasks();
    /*  UART Buffer Processing and Data Logging   */
    ProcessUSARTbuffer();
        
/*---------------------------------------------------------------------------------------------------------*/
/* Main Function Start                                                                                            */
/*---------------------------------------------------------------------------------------------------------*/
}
    
return EXIT_FAILURE;
/*---------------------------------------------------------------------------------------------------------*/
/* Main Function End                                                                                            */
/*---------------------------------------------------------------------------------------------------------*/
}
    
