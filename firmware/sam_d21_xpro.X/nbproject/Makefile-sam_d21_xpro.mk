#
# Generated Makefile - do not edit!
#
# Edit the Makefile in the project folder instead (../Makefile). Each target
# has a -pre and a -post target defined where you can add customized code.
#
# This makefile implements configuration specific macros and targets.


# Include project Makefile
ifeq "${IGNORE_LOCAL}" "TRUE"
# do not include local makefile. User is passing all local related variables already
else
include Makefile
# Include makefile containing local settings
ifeq "$(wildcard nbproject/Makefile-local-sam_d21_xpro.mk)" "nbproject/Makefile-local-sam_d21_xpro.mk"
include nbproject/Makefile-local-sam_d21_xpro.mk
endif
endif

# Environment
MKDIR=gnumkdir -p
RM=rm -f 
MV=mv 
CP=cp 

# Macros
CND_CONF=sam_d21_xpro
ifeq ($(TYPE_IMAGE), DEBUG_RUN)
IMAGE_TYPE=debug
OUTPUT_SUFFIX=elf
DEBUGGABLE_SUFFIX=elf
FINAL_IMAGE=${DISTDIR}/sam_d21_xpro.X.${IMAGE_TYPE}.${OUTPUT_SUFFIX}
else
IMAGE_TYPE=production
OUTPUT_SUFFIX=hex
DEBUGGABLE_SUFFIX=elf
FINAL_IMAGE=${DISTDIR}/sam_d21_xpro.X.${IMAGE_TYPE}.${OUTPUT_SUFFIX}
endif

ifeq ($(COMPARE_BUILD), true)
COMPARISON_BUILD=-mafrlcsj
else
COMPARISON_BUILD=
endif

# Object Directory
OBJECTDIR=build/${CND_CONF}/${IMAGE_TYPE}

# Distribution Directory
DISTDIR=dist/${CND_CONF}/${IMAGE_TYPE}

# Source Files Quoted if spaced
SOURCEFILES_QUOTED_IF_SPACED=../src/config/sam_d21_xpro/bsp/bsp.c ../src/config/sam_d21_xpro/driver/i2c/src/drv_i2c.c ../src/config/sam_d21_xpro/driver/sdspi/src/drv_sdspi.c ../src/config/sam_d21_xpro/driver/sdspi/src/drv_sdspi_driver_interface.c ../src/config/sam_d21_xpro/driver/sdspi/src/drv_sdspi_file_system.c ../src/config/sam_d21_xpro/driver/spi/src/drv_spi.c ../src/config/sam_d21_xpro/driver/usb/usbfsv1/src/drv_usbfsv1.c ../src/config/sam_d21_xpro/driver/usb/usbfsv1/src/drv_usbfsv1_host.c ../src/config/sam_d21_xpro/peripheral/adc/plib_adc.c ../src/config/sam_d21_xpro/peripheral/clock/plib_clock.c ../src/config/sam_d21_xpro/peripheral/eic/plib_eic.c ../src/config/sam_d21_xpro/peripheral/evsys/plib_evsys.c ../src/config/sam_d21_xpro/peripheral/nvic/plib_nvic.c ../src/config/sam_d21_xpro/peripheral/nvmctrl/plib_nvmctrl.c ../src/config/sam_d21_xpro/peripheral/port/plib_port.c ../src/config/sam_d21_xpro/peripheral/sercom/i2c_master/plib_sercom2_i2c_master.c ../src/config/sam_d21_xpro/peripheral/sercom/spi_master/plib_sercom5_spi_master.c ../src/config/sam_d21_xpro/peripheral/sercom/usart/plib_sercom3_usart.c ../src/config/sam_d21_xpro/peripheral/sercom/usart/plib_sercom0_usart.c ../src/config/sam_d21_xpro/peripheral/systick/plib_systick.c ../src/config/sam_d21_xpro/peripheral/tcc/plib_tcc0.c ../src/config/sam_d21_xpro/stdio/xc32_monitor.c ../src/config/sam_d21_xpro/system/dma/sys_dma.c ../src/config/sam_d21_xpro/system/fs/fat_fs/file_system/ff.c ../src/config/sam_d21_xpro/system/fs/fat_fs/file_system/ffunicode.c ../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access/diskio.c ../src/config/sam_d21_xpro/system/fs/src/sys_fs.c ../src/config/sam_d21_xpro/system/fs/src/sys_fs_media_manager.c ../src/config/sam_d21_xpro/system/fs/src/sys_fs_fat_interface.c ../src/config/sam_d21_xpro/system/int/src/sys_int.c ../src/config/sam_d21_xpro/system/time/src/sys_time.c ../src/config/sam_d21_xpro/usb/src/usb_host_msd.c ../src/config/sam_d21_xpro/usb/src/usb_host.c ../src/config/sam_d21_xpro/usb/src/usb_host_scsi.c ../src/config/sam_d21_xpro/initialization.c ../src/config/sam_d21_xpro/interrupts.c ../src/config/sam_d21_xpro/exceptions.c ../src/config/sam_d21_xpro/startup_xc32.c ../src/config/sam_d21_xpro/libc_syscalls.c ../src/config/sam_d21_xpro/tasks.c ../src/config/sam_d21_xpro/usb_host_init_data.c ../src/main.c ../src/app.c

# Object Files Quoted if spaced
OBJECTFILES_QUOTED_IF_SPACED=${OBJECTDIR}/_ext/1011596308/bsp.o ${OBJECTDIR}/_ext/1912326381/drv_i2c.o ${OBJECTDIR}/_ext/283281740/drv_sdspi.o ${OBJECTDIR}/_ext/283281740/drv_sdspi_driver_interface.o ${OBJECTDIR}/_ext/283281740/drv_sdspi_file_system.o ${OBJECTDIR}/_ext/153324325/drv_spi.o ${OBJECTDIR}/_ext/488633594/drv_usbfsv1.o ${OBJECTDIR}/_ext/488633594/drv_usbfsv1_host.o ${OBJECTDIR}/_ext/2010548072/plib_adc.o ${OBJECTDIR}/_ext/600686086/plib_clock.o ${OBJECTDIR}/_ext/2010544073/plib_eic.o ${OBJECTDIR}/_ext/602835572/plib_evsys.o ${OBJECTDIR}/_ext/2097924074/plib_nvic.o ${OBJECTDIR}/_ext/1104193656/plib_nvmctrl.o ${OBJECTDIR}/_ext/2097977225/plib_port.o ${OBJECTDIR}/_ext/1499407027/plib_sercom2_i2c_master.o ${OBJECTDIR}/_ext/1990641669/plib_sercom5_spi_master.o ${OBJECTDIR}/_ext/1136425057/plib_sercom3_usart.o ${OBJECTDIR}/_ext/1136425057/plib_sercom0_usart.o ${OBJECTDIR}/_ext/869718558/plib_systick.o ${OBJECTDIR}/_ext/2010529844/plib_tcc0.o ${OBJECTDIR}/_ext/1497164574/xc32_monitor.o ${OBJECTDIR}/_ext/2025987491/sys_dma.o ${OBJECTDIR}/_ext/1595845021/ff.o ${OBJECTDIR}/_ext/1595845021/ffunicode.o ${OBJECTDIR}/_ext/337303764/diskio.o ${OBJECTDIR}/_ext/920642281/sys_fs.o ${OBJECTDIR}/_ext/920642281/sys_fs_media_manager.o ${OBJECTDIR}/_ext/920642281/sys_fs_fat_interface.o ${OBJECTDIR}/_ext/189042961/sys_int.o ${OBJECTDIR}/_ext/130570711/sys_time.o ${OBJECTDIR}/_ext/1703922222/usb_host_msd.o ${OBJECTDIR}/_ext/1703922222/usb_host.o ${OBJECTDIR}/_ext/1703922222/usb_host_scsi.o ${OBJECTDIR}/_ext/128142748/initialization.o ${OBJECTDIR}/_ext/128142748/interrupts.o ${OBJECTDIR}/_ext/128142748/exceptions.o ${OBJECTDIR}/_ext/128142748/startup_xc32.o ${OBJECTDIR}/_ext/128142748/libc_syscalls.o ${OBJECTDIR}/_ext/128142748/tasks.o ${OBJECTDIR}/_ext/128142748/usb_host_init_data.o ${OBJECTDIR}/_ext/1360937237/main.o ${OBJECTDIR}/_ext/1360937237/app.o
POSSIBLE_DEPFILES=${OBJECTDIR}/_ext/1011596308/bsp.o.d ${OBJECTDIR}/_ext/1912326381/drv_i2c.o.d ${OBJECTDIR}/_ext/283281740/drv_sdspi.o.d ${OBJECTDIR}/_ext/283281740/drv_sdspi_driver_interface.o.d ${OBJECTDIR}/_ext/283281740/drv_sdspi_file_system.o.d ${OBJECTDIR}/_ext/153324325/drv_spi.o.d ${OBJECTDIR}/_ext/488633594/drv_usbfsv1.o.d ${OBJECTDIR}/_ext/488633594/drv_usbfsv1_host.o.d ${OBJECTDIR}/_ext/2010548072/plib_adc.o.d ${OBJECTDIR}/_ext/600686086/plib_clock.o.d ${OBJECTDIR}/_ext/2010544073/plib_eic.o.d ${OBJECTDIR}/_ext/602835572/plib_evsys.o.d ${OBJECTDIR}/_ext/2097924074/plib_nvic.o.d ${OBJECTDIR}/_ext/1104193656/plib_nvmctrl.o.d ${OBJECTDIR}/_ext/2097977225/plib_port.o.d ${OBJECTDIR}/_ext/1499407027/plib_sercom2_i2c_master.o.d ${OBJECTDIR}/_ext/1990641669/plib_sercom5_spi_master.o.d ${OBJECTDIR}/_ext/1136425057/plib_sercom3_usart.o.d ${OBJECTDIR}/_ext/1136425057/plib_sercom0_usart.o.d ${OBJECTDIR}/_ext/869718558/plib_systick.o.d ${OBJECTDIR}/_ext/2010529844/plib_tcc0.o.d ${OBJECTDIR}/_ext/1497164574/xc32_monitor.o.d ${OBJECTDIR}/_ext/2025987491/sys_dma.o.d ${OBJECTDIR}/_ext/1595845021/ff.o.d ${OBJECTDIR}/_ext/1595845021/ffunicode.o.d ${OBJECTDIR}/_ext/337303764/diskio.o.d ${OBJECTDIR}/_ext/920642281/sys_fs.o.d ${OBJECTDIR}/_ext/920642281/sys_fs_media_manager.o.d ${OBJECTDIR}/_ext/920642281/sys_fs_fat_interface.o.d ${OBJECTDIR}/_ext/189042961/sys_int.o.d ${OBJECTDIR}/_ext/130570711/sys_time.o.d ${OBJECTDIR}/_ext/1703922222/usb_host_msd.o.d ${OBJECTDIR}/_ext/1703922222/usb_host.o.d ${OBJECTDIR}/_ext/1703922222/usb_host_scsi.o.d ${OBJECTDIR}/_ext/128142748/initialization.o.d ${OBJECTDIR}/_ext/128142748/interrupts.o.d ${OBJECTDIR}/_ext/128142748/exceptions.o.d ${OBJECTDIR}/_ext/128142748/startup_xc32.o.d ${OBJECTDIR}/_ext/128142748/libc_syscalls.o.d ${OBJECTDIR}/_ext/128142748/tasks.o.d ${OBJECTDIR}/_ext/128142748/usb_host_init_data.o.d ${OBJECTDIR}/_ext/1360937237/main.o.d ${OBJECTDIR}/_ext/1360937237/app.o.d

# Object Files
OBJECTFILES=${OBJECTDIR}/_ext/1011596308/bsp.o ${OBJECTDIR}/_ext/1912326381/drv_i2c.o ${OBJECTDIR}/_ext/283281740/drv_sdspi.o ${OBJECTDIR}/_ext/283281740/drv_sdspi_driver_interface.o ${OBJECTDIR}/_ext/283281740/drv_sdspi_file_system.o ${OBJECTDIR}/_ext/153324325/drv_spi.o ${OBJECTDIR}/_ext/488633594/drv_usbfsv1.o ${OBJECTDIR}/_ext/488633594/drv_usbfsv1_host.o ${OBJECTDIR}/_ext/2010548072/plib_adc.o ${OBJECTDIR}/_ext/600686086/plib_clock.o ${OBJECTDIR}/_ext/2010544073/plib_eic.o ${OBJECTDIR}/_ext/602835572/plib_evsys.o ${OBJECTDIR}/_ext/2097924074/plib_nvic.o ${OBJECTDIR}/_ext/1104193656/plib_nvmctrl.o ${OBJECTDIR}/_ext/2097977225/plib_port.o ${OBJECTDIR}/_ext/1499407027/plib_sercom2_i2c_master.o ${OBJECTDIR}/_ext/1990641669/plib_sercom5_spi_master.o ${OBJECTDIR}/_ext/1136425057/plib_sercom3_usart.o ${OBJECTDIR}/_ext/1136425057/plib_sercom0_usart.o ${OBJECTDIR}/_ext/869718558/plib_systick.o ${OBJECTDIR}/_ext/2010529844/plib_tcc0.o ${OBJECTDIR}/_ext/1497164574/xc32_monitor.o ${OBJECTDIR}/_ext/2025987491/sys_dma.o ${OBJECTDIR}/_ext/1595845021/ff.o ${OBJECTDIR}/_ext/1595845021/ffunicode.o ${OBJECTDIR}/_ext/337303764/diskio.o ${OBJECTDIR}/_ext/920642281/sys_fs.o ${OBJECTDIR}/_ext/920642281/sys_fs_media_manager.o ${OBJECTDIR}/_ext/920642281/sys_fs_fat_interface.o ${OBJECTDIR}/_ext/189042961/sys_int.o ${OBJECTDIR}/_ext/130570711/sys_time.o ${OBJECTDIR}/_ext/1703922222/usb_host_msd.o ${OBJECTDIR}/_ext/1703922222/usb_host.o ${OBJECTDIR}/_ext/1703922222/usb_host_scsi.o ${OBJECTDIR}/_ext/128142748/initialization.o ${OBJECTDIR}/_ext/128142748/interrupts.o ${OBJECTDIR}/_ext/128142748/exceptions.o ${OBJECTDIR}/_ext/128142748/startup_xc32.o ${OBJECTDIR}/_ext/128142748/libc_syscalls.o ${OBJECTDIR}/_ext/128142748/tasks.o ${OBJECTDIR}/_ext/128142748/usb_host_init_data.o ${OBJECTDIR}/_ext/1360937237/main.o ${OBJECTDIR}/_ext/1360937237/app.o

# Source Files
SOURCEFILES=../src/config/sam_d21_xpro/bsp/bsp.c ../src/config/sam_d21_xpro/driver/i2c/src/drv_i2c.c ../src/config/sam_d21_xpro/driver/sdspi/src/drv_sdspi.c ../src/config/sam_d21_xpro/driver/sdspi/src/drv_sdspi_driver_interface.c ../src/config/sam_d21_xpro/driver/sdspi/src/drv_sdspi_file_system.c ../src/config/sam_d21_xpro/driver/spi/src/drv_spi.c ../src/config/sam_d21_xpro/driver/usb/usbfsv1/src/drv_usbfsv1.c ../src/config/sam_d21_xpro/driver/usb/usbfsv1/src/drv_usbfsv1_host.c ../src/config/sam_d21_xpro/peripheral/adc/plib_adc.c ../src/config/sam_d21_xpro/peripheral/clock/plib_clock.c ../src/config/sam_d21_xpro/peripheral/eic/plib_eic.c ../src/config/sam_d21_xpro/peripheral/evsys/plib_evsys.c ../src/config/sam_d21_xpro/peripheral/nvic/plib_nvic.c ../src/config/sam_d21_xpro/peripheral/nvmctrl/plib_nvmctrl.c ../src/config/sam_d21_xpro/peripheral/port/plib_port.c ../src/config/sam_d21_xpro/peripheral/sercom/i2c_master/plib_sercom2_i2c_master.c ../src/config/sam_d21_xpro/peripheral/sercom/spi_master/plib_sercom5_spi_master.c ../src/config/sam_d21_xpro/peripheral/sercom/usart/plib_sercom3_usart.c ../src/config/sam_d21_xpro/peripheral/sercom/usart/plib_sercom0_usart.c ../src/config/sam_d21_xpro/peripheral/systick/plib_systick.c ../src/config/sam_d21_xpro/peripheral/tcc/plib_tcc0.c ../src/config/sam_d21_xpro/stdio/xc32_monitor.c ../src/config/sam_d21_xpro/system/dma/sys_dma.c ../src/config/sam_d21_xpro/system/fs/fat_fs/file_system/ff.c ../src/config/sam_d21_xpro/system/fs/fat_fs/file_system/ffunicode.c ../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access/diskio.c ../src/config/sam_d21_xpro/system/fs/src/sys_fs.c ../src/config/sam_d21_xpro/system/fs/src/sys_fs_media_manager.c ../src/config/sam_d21_xpro/system/fs/src/sys_fs_fat_interface.c ../src/config/sam_d21_xpro/system/int/src/sys_int.c ../src/config/sam_d21_xpro/system/time/src/sys_time.c ../src/config/sam_d21_xpro/usb/src/usb_host_msd.c ../src/config/sam_d21_xpro/usb/src/usb_host.c ../src/config/sam_d21_xpro/usb/src/usb_host_scsi.c ../src/config/sam_d21_xpro/initialization.c ../src/config/sam_d21_xpro/interrupts.c ../src/config/sam_d21_xpro/exceptions.c ../src/config/sam_d21_xpro/startup_xc32.c ../src/config/sam_d21_xpro/libc_syscalls.c ../src/config/sam_d21_xpro/tasks.c ../src/config/sam_d21_xpro/usb_host_init_data.c ../src/main.c ../src/app.c



CFLAGS=
ASFLAGS=
LDLIBSOPTIONS=

############# Tool locations ##########################################
# If you copy a project from one host to another, the path where the  #
# compiler is installed may be different.                             #
# If you open this project with MPLAB X in the new host, this         #
# makefile will be regenerated and the paths will be corrected.       #
#######################################################################
# fixDeps replaces a bunch of sed/cat/printf statements that slow down the build
FIXDEPS=fixDeps

.build-conf:  ${BUILD_SUBPROJECTS}
ifneq ($(INFORMATION_MESSAGE), )
	@echo $(INFORMATION_MESSAGE)
endif
	${MAKE}  -f nbproject/Makefile-sam_d21_xpro.mk ${DISTDIR}/sam_d21_xpro.X.${IMAGE_TYPE}.${OUTPUT_SUFFIX}

MP_PROCESSOR_OPTION=ATSAMD21J18A
MP_LINKER_FILE_OPTION=,--script=../src/config/sam_d21_xpro/ATSAMD21J18A.ld
# ------------------------------------------------------------------------------------
# Rules for buildStep: assemble
ifeq ($(TYPE_IMAGE), DEBUG_RUN)
else
endif

# ------------------------------------------------------------------------------------
# Rules for buildStep: assembleWithPreprocess
ifeq ($(TYPE_IMAGE), DEBUG_RUN)
else
endif

# ------------------------------------------------------------------------------------
# Rules for buildStep: compile
ifeq ($(TYPE_IMAGE), DEBUG_RUN)
${OBJECTDIR}/_ext/1011596308/bsp.o: ../src/config/sam_d21_xpro/bsp/bsp.c  .generated_files/flags/sam_d21_xpro/115bf8851ccebe6240a67492ee68f3812cae685f .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1011596308" 
	@${RM} ${OBJECTDIR}/_ext/1011596308/bsp.o.d 
	@${RM} ${OBJECTDIR}/_ext/1011596308/bsp.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1011596308/bsp.o.d" -o ${OBJECTDIR}/_ext/1011596308/bsp.o ../src/config/sam_d21_xpro/bsp/bsp.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/1912326381/drv_i2c.o: ../src/config/sam_d21_xpro/driver/i2c/src/drv_i2c.c  .generated_files/flags/sam_d21_xpro/653b20a3c60903ed07c344c71d8b940ece223901 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1912326381" 
	@${RM} ${OBJECTDIR}/_ext/1912326381/drv_i2c.o.d 
	@${RM} ${OBJECTDIR}/_ext/1912326381/drv_i2c.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1912326381/drv_i2c.o.d" -o ${OBJECTDIR}/_ext/1912326381/drv_i2c.o ../src/config/sam_d21_xpro/driver/i2c/src/drv_i2c.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/283281740/drv_sdspi.o: ../src/config/sam_d21_xpro/driver/sdspi/src/drv_sdspi.c  .generated_files/flags/sam_d21_xpro/aff225223155e79c7bc6283b892347474b2dd974 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/283281740" 
	@${RM} ${OBJECTDIR}/_ext/283281740/drv_sdspi.o.d 
	@${RM} ${OBJECTDIR}/_ext/283281740/drv_sdspi.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/283281740/drv_sdspi.o.d" -o ${OBJECTDIR}/_ext/283281740/drv_sdspi.o ../src/config/sam_d21_xpro/driver/sdspi/src/drv_sdspi.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/283281740/drv_sdspi_driver_interface.o: ../src/config/sam_d21_xpro/driver/sdspi/src/drv_sdspi_driver_interface.c  .generated_files/flags/sam_d21_xpro/df8684c79be05b60cc79e94dd4ced940c10ac8de .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/283281740" 
	@${RM} ${OBJECTDIR}/_ext/283281740/drv_sdspi_driver_interface.o.d 
	@${RM} ${OBJECTDIR}/_ext/283281740/drv_sdspi_driver_interface.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/283281740/drv_sdspi_driver_interface.o.d" -o ${OBJECTDIR}/_ext/283281740/drv_sdspi_driver_interface.o ../src/config/sam_d21_xpro/driver/sdspi/src/drv_sdspi_driver_interface.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/283281740/drv_sdspi_file_system.o: ../src/config/sam_d21_xpro/driver/sdspi/src/drv_sdspi_file_system.c  .generated_files/flags/sam_d21_xpro/a188abab54107dbc21be3375190c395c6db3cf05 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/283281740" 
	@${RM} ${OBJECTDIR}/_ext/283281740/drv_sdspi_file_system.o.d 
	@${RM} ${OBJECTDIR}/_ext/283281740/drv_sdspi_file_system.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/283281740/drv_sdspi_file_system.o.d" -o ${OBJECTDIR}/_ext/283281740/drv_sdspi_file_system.o ../src/config/sam_d21_xpro/driver/sdspi/src/drv_sdspi_file_system.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/153324325/drv_spi.o: ../src/config/sam_d21_xpro/driver/spi/src/drv_spi.c  .generated_files/flags/sam_d21_xpro/6fc1b8c22a822a86e73d8e9f0c21a623015ed18b .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/153324325" 
	@${RM} ${OBJECTDIR}/_ext/153324325/drv_spi.o.d 
	@${RM} ${OBJECTDIR}/_ext/153324325/drv_spi.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/153324325/drv_spi.o.d" -o ${OBJECTDIR}/_ext/153324325/drv_spi.o ../src/config/sam_d21_xpro/driver/spi/src/drv_spi.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/488633594/drv_usbfsv1.o: ../src/config/sam_d21_xpro/driver/usb/usbfsv1/src/drv_usbfsv1.c  .generated_files/flags/sam_d21_xpro/62ff0c5c944778f7bf1faa69a5c491fafb01b632 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/488633594" 
	@${RM} ${OBJECTDIR}/_ext/488633594/drv_usbfsv1.o.d 
	@${RM} ${OBJECTDIR}/_ext/488633594/drv_usbfsv1.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/488633594/drv_usbfsv1.o.d" -o ${OBJECTDIR}/_ext/488633594/drv_usbfsv1.o ../src/config/sam_d21_xpro/driver/usb/usbfsv1/src/drv_usbfsv1.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/488633594/drv_usbfsv1_host.o: ../src/config/sam_d21_xpro/driver/usb/usbfsv1/src/drv_usbfsv1_host.c  .generated_files/flags/sam_d21_xpro/21c381021a3f2791caf59a20eae5647680f05e5 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/488633594" 
	@${RM} ${OBJECTDIR}/_ext/488633594/drv_usbfsv1_host.o.d 
	@${RM} ${OBJECTDIR}/_ext/488633594/drv_usbfsv1_host.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/488633594/drv_usbfsv1_host.o.d" -o ${OBJECTDIR}/_ext/488633594/drv_usbfsv1_host.o ../src/config/sam_d21_xpro/driver/usb/usbfsv1/src/drv_usbfsv1_host.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/2010548072/plib_adc.o: ../src/config/sam_d21_xpro/peripheral/adc/plib_adc.c  .generated_files/flags/sam_d21_xpro/6b72b01be88c36af24b205c1f82509f5eec884f8 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/2010548072" 
	@${RM} ${OBJECTDIR}/_ext/2010548072/plib_adc.o.d 
	@${RM} ${OBJECTDIR}/_ext/2010548072/plib_adc.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/2010548072/plib_adc.o.d" -o ${OBJECTDIR}/_ext/2010548072/plib_adc.o ../src/config/sam_d21_xpro/peripheral/adc/plib_adc.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/600686086/plib_clock.o: ../src/config/sam_d21_xpro/peripheral/clock/plib_clock.c  .generated_files/flags/sam_d21_xpro/7fae119ede158c2612f618979bfe008bddb04046 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/600686086" 
	@${RM} ${OBJECTDIR}/_ext/600686086/plib_clock.o.d 
	@${RM} ${OBJECTDIR}/_ext/600686086/plib_clock.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/600686086/plib_clock.o.d" -o ${OBJECTDIR}/_ext/600686086/plib_clock.o ../src/config/sam_d21_xpro/peripheral/clock/plib_clock.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/2010544073/plib_eic.o: ../src/config/sam_d21_xpro/peripheral/eic/plib_eic.c  .generated_files/flags/sam_d21_xpro/d74147ed73a6fd9cc2f4885ceeeba9b744d4011c .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/2010544073" 
	@${RM} ${OBJECTDIR}/_ext/2010544073/plib_eic.o.d 
	@${RM} ${OBJECTDIR}/_ext/2010544073/plib_eic.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/2010544073/plib_eic.o.d" -o ${OBJECTDIR}/_ext/2010544073/plib_eic.o ../src/config/sam_d21_xpro/peripheral/eic/plib_eic.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/602835572/plib_evsys.o: ../src/config/sam_d21_xpro/peripheral/evsys/plib_evsys.c  .generated_files/flags/sam_d21_xpro/78c631d8dca4e5391f776d36511376065c2a0bb8 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/602835572" 
	@${RM} ${OBJECTDIR}/_ext/602835572/plib_evsys.o.d 
	@${RM} ${OBJECTDIR}/_ext/602835572/plib_evsys.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/602835572/plib_evsys.o.d" -o ${OBJECTDIR}/_ext/602835572/plib_evsys.o ../src/config/sam_d21_xpro/peripheral/evsys/plib_evsys.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/2097924074/plib_nvic.o: ../src/config/sam_d21_xpro/peripheral/nvic/plib_nvic.c  .generated_files/flags/sam_d21_xpro/3ca151d499d3054d8938fb3f6f3f6a0d4e32a242 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/2097924074" 
	@${RM} ${OBJECTDIR}/_ext/2097924074/plib_nvic.o.d 
	@${RM} ${OBJECTDIR}/_ext/2097924074/plib_nvic.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/2097924074/plib_nvic.o.d" -o ${OBJECTDIR}/_ext/2097924074/plib_nvic.o ../src/config/sam_d21_xpro/peripheral/nvic/plib_nvic.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/1104193656/plib_nvmctrl.o: ../src/config/sam_d21_xpro/peripheral/nvmctrl/plib_nvmctrl.c  .generated_files/flags/sam_d21_xpro/45361445c20aa1613db12837ff966f2a8b530dce .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1104193656" 
	@${RM} ${OBJECTDIR}/_ext/1104193656/plib_nvmctrl.o.d 
	@${RM} ${OBJECTDIR}/_ext/1104193656/plib_nvmctrl.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1104193656/plib_nvmctrl.o.d" -o ${OBJECTDIR}/_ext/1104193656/plib_nvmctrl.o ../src/config/sam_d21_xpro/peripheral/nvmctrl/plib_nvmctrl.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/2097977225/plib_port.o: ../src/config/sam_d21_xpro/peripheral/port/plib_port.c  .generated_files/flags/sam_d21_xpro/179fc22c42bb790a0347828f9f0ebebac2c73945 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/2097977225" 
	@${RM} ${OBJECTDIR}/_ext/2097977225/plib_port.o.d 
	@${RM} ${OBJECTDIR}/_ext/2097977225/plib_port.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/2097977225/plib_port.o.d" -o ${OBJECTDIR}/_ext/2097977225/plib_port.o ../src/config/sam_d21_xpro/peripheral/port/plib_port.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/1499407027/plib_sercom2_i2c_master.o: ../src/config/sam_d21_xpro/peripheral/sercom/i2c_master/plib_sercom2_i2c_master.c  .generated_files/flags/sam_d21_xpro/cc1b54198693c7fc9dffc0261f7f20c40c301895 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1499407027" 
	@${RM} ${OBJECTDIR}/_ext/1499407027/plib_sercom2_i2c_master.o.d 
	@${RM} ${OBJECTDIR}/_ext/1499407027/plib_sercom2_i2c_master.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1499407027/plib_sercom2_i2c_master.o.d" -o ${OBJECTDIR}/_ext/1499407027/plib_sercom2_i2c_master.o ../src/config/sam_d21_xpro/peripheral/sercom/i2c_master/plib_sercom2_i2c_master.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/1990641669/plib_sercom5_spi_master.o: ../src/config/sam_d21_xpro/peripheral/sercom/spi_master/plib_sercom5_spi_master.c  .generated_files/flags/sam_d21_xpro/e5c6ea8a4ec1f5c6f4b2be947f84398b2eabc47d .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1990641669" 
	@${RM} ${OBJECTDIR}/_ext/1990641669/plib_sercom5_spi_master.o.d 
	@${RM} ${OBJECTDIR}/_ext/1990641669/plib_sercom5_spi_master.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1990641669/plib_sercom5_spi_master.o.d" -o ${OBJECTDIR}/_ext/1990641669/plib_sercom5_spi_master.o ../src/config/sam_d21_xpro/peripheral/sercom/spi_master/plib_sercom5_spi_master.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/1136425057/plib_sercom3_usart.o: ../src/config/sam_d21_xpro/peripheral/sercom/usart/plib_sercom3_usart.c  .generated_files/flags/sam_d21_xpro/b58e7358f723aea13b984adc68bdfc498eee45ec .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1136425057" 
	@${RM} ${OBJECTDIR}/_ext/1136425057/plib_sercom3_usart.o.d 
	@${RM} ${OBJECTDIR}/_ext/1136425057/plib_sercom3_usart.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1136425057/plib_sercom3_usart.o.d" -o ${OBJECTDIR}/_ext/1136425057/plib_sercom3_usart.o ../src/config/sam_d21_xpro/peripheral/sercom/usart/plib_sercom3_usart.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/1136425057/plib_sercom0_usart.o: ../src/config/sam_d21_xpro/peripheral/sercom/usart/plib_sercom0_usart.c  .generated_files/flags/sam_d21_xpro/351ce393bffebc15b124d2b85b97a33b2e20fe79 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1136425057" 
	@${RM} ${OBJECTDIR}/_ext/1136425057/plib_sercom0_usart.o.d 
	@${RM} ${OBJECTDIR}/_ext/1136425057/plib_sercom0_usart.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1136425057/plib_sercom0_usart.o.d" -o ${OBJECTDIR}/_ext/1136425057/plib_sercom0_usart.o ../src/config/sam_d21_xpro/peripheral/sercom/usart/plib_sercom0_usart.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/869718558/plib_systick.o: ../src/config/sam_d21_xpro/peripheral/systick/plib_systick.c  .generated_files/flags/sam_d21_xpro/95db1fcb64737e6e6588a48fd36de31be6a2d11f .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/869718558" 
	@${RM} ${OBJECTDIR}/_ext/869718558/plib_systick.o.d 
	@${RM} ${OBJECTDIR}/_ext/869718558/plib_systick.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/869718558/plib_systick.o.d" -o ${OBJECTDIR}/_ext/869718558/plib_systick.o ../src/config/sam_d21_xpro/peripheral/systick/plib_systick.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/2010529844/plib_tcc0.o: ../src/config/sam_d21_xpro/peripheral/tcc/plib_tcc0.c  .generated_files/flags/sam_d21_xpro/cbdc74335a4f09015d198b08e1915ca49aea2301 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/2010529844" 
	@${RM} ${OBJECTDIR}/_ext/2010529844/plib_tcc0.o.d 
	@${RM} ${OBJECTDIR}/_ext/2010529844/plib_tcc0.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/2010529844/plib_tcc0.o.d" -o ${OBJECTDIR}/_ext/2010529844/plib_tcc0.o ../src/config/sam_d21_xpro/peripheral/tcc/plib_tcc0.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/1497164574/xc32_monitor.o: ../src/config/sam_d21_xpro/stdio/xc32_monitor.c  .generated_files/flags/sam_d21_xpro/ba1ec0d7caef1e98448dd4ee56c4c1af5032dda8 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1497164574" 
	@${RM} ${OBJECTDIR}/_ext/1497164574/xc32_monitor.o.d 
	@${RM} ${OBJECTDIR}/_ext/1497164574/xc32_monitor.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1497164574/xc32_monitor.o.d" -o ${OBJECTDIR}/_ext/1497164574/xc32_monitor.o ../src/config/sam_d21_xpro/stdio/xc32_monitor.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/2025987491/sys_dma.o: ../src/config/sam_d21_xpro/system/dma/sys_dma.c  .generated_files/flags/sam_d21_xpro/11fa11cb1bece3efab93cf242b10bf79b288dcf5 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/2025987491" 
	@${RM} ${OBJECTDIR}/_ext/2025987491/sys_dma.o.d 
	@${RM} ${OBJECTDIR}/_ext/2025987491/sys_dma.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/2025987491/sys_dma.o.d" -o ${OBJECTDIR}/_ext/2025987491/sys_dma.o ../src/config/sam_d21_xpro/system/dma/sys_dma.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/1595845021/ff.o: ../src/config/sam_d21_xpro/system/fs/fat_fs/file_system/ff.c  .generated_files/flags/sam_d21_xpro/152b17d6a172a2632d882261692e6b0681deb297 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1595845021" 
	@${RM} ${OBJECTDIR}/_ext/1595845021/ff.o.d 
	@${RM} ${OBJECTDIR}/_ext/1595845021/ff.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1595845021/ff.o.d" -o ${OBJECTDIR}/_ext/1595845021/ff.o ../src/config/sam_d21_xpro/system/fs/fat_fs/file_system/ff.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/1595845021/ffunicode.o: ../src/config/sam_d21_xpro/system/fs/fat_fs/file_system/ffunicode.c  .generated_files/flags/sam_d21_xpro/2bf35142b2eb017fbbb45e9d2eda5230faa80240 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1595845021" 
	@${RM} ${OBJECTDIR}/_ext/1595845021/ffunicode.o.d 
	@${RM} ${OBJECTDIR}/_ext/1595845021/ffunicode.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1595845021/ffunicode.o.d" -o ${OBJECTDIR}/_ext/1595845021/ffunicode.o ../src/config/sam_d21_xpro/system/fs/fat_fs/file_system/ffunicode.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/337303764/diskio.o: ../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access/diskio.c  .generated_files/flags/sam_d21_xpro/17c41baf435f94e0743e9a48f0eb22f51f43ff76 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/337303764" 
	@${RM} ${OBJECTDIR}/_ext/337303764/diskio.o.d 
	@${RM} ${OBJECTDIR}/_ext/337303764/diskio.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/337303764/diskio.o.d" -o ${OBJECTDIR}/_ext/337303764/diskio.o ../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access/diskio.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/920642281/sys_fs.o: ../src/config/sam_d21_xpro/system/fs/src/sys_fs.c  .generated_files/flags/sam_d21_xpro/35be026a443e5eea69a2c00a7a52d782b94299fd .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/920642281" 
	@${RM} ${OBJECTDIR}/_ext/920642281/sys_fs.o.d 
	@${RM} ${OBJECTDIR}/_ext/920642281/sys_fs.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/920642281/sys_fs.o.d" -o ${OBJECTDIR}/_ext/920642281/sys_fs.o ../src/config/sam_d21_xpro/system/fs/src/sys_fs.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/920642281/sys_fs_media_manager.o: ../src/config/sam_d21_xpro/system/fs/src/sys_fs_media_manager.c  .generated_files/flags/sam_d21_xpro/e3653abfdf5189221a708f006eb484c5c44bcaf6 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/920642281" 
	@${RM} ${OBJECTDIR}/_ext/920642281/sys_fs_media_manager.o.d 
	@${RM} ${OBJECTDIR}/_ext/920642281/sys_fs_media_manager.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/920642281/sys_fs_media_manager.o.d" -o ${OBJECTDIR}/_ext/920642281/sys_fs_media_manager.o ../src/config/sam_d21_xpro/system/fs/src/sys_fs_media_manager.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/920642281/sys_fs_fat_interface.o: ../src/config/sam_d21_xpro/system/fs/src/sys_fs_fat_interface.c  .generated_files/flags/sam_d21_xpro/e38f4fa62e07c826ff0914dab6c7a9358ccc485a .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/920642281" 
	@${RM} ${OBJECTDIR}/_ext/920642281/sys_fs_fat_interface.o.d 
	@${RM} ${OBJECTDIR}/_ext/920642281/sys_fs_fat_interface.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/920642281/sys_fs_fat_interface.o.d" -o ${OBJECTDIR}/_ext/920642281/sys_fs_fat_interface.o ../src/config/sam_d21_xpro/system/fs/src/sys_fs_fat_interface.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/189042961/sys_int.o: ../src/config/sam_d21_xpro/system/int/src/sys_int.c  .generated_files/flags/sam_d21_xpro/d21718988fd4467aacd1d89373ff0941c12cc3d5 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/189042961" 
	@${RM} ${OBJECTDIR}/_ext/189042961/sys_int.o.d 
	@${RM} ${OBJECTDIR}/_ext/189042961/sys_int.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/189042961/sys_int.o.d" -o ${OBJECTDIR}/_ext/189042961/sys_int.o ../src/config/sam_d21_xpro/system/int/src/sys_int.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/130570711/sys_time.o: ../src/config/sam_d21_xpro/system/time/src/sys_time.c  .generated_files/flags/sam_d21_xpro/8a13f5306c32625d49750ae377f0db93478d7cab .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/130570711" 
	@${RM} ${OBJECTDIR}/_ext/130570711/sys_time.o.d 
	@${RM} ${OBJECTDIR}/_ext/130570711/sys_time.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/130570711/sys_time.o.d" -o ${OBJECTDIR}/_ext/130570711/sys_time.o ../src/config/sam_d21_xpro/system/time/src/sys_time.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/1703922222/usb_host_msd.o: ../src/config/sam_d21_xpro/usb/src/usb_host_msd.c  .generated_files/flags/sam_d21_xpro/7debcc0c78b5058c21abbf2efeca300f2367e4fd .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1703922222" 
	@${RM} ${OBJECTDIR}/_ext/1703922222/usb_host_msd.o.d 
	@${RM} ${OBJECTDIR}/_ext/1703922222/usb_host_msd.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1703922222/usb_host_msd.o.d" -o ${OBJECTDIR}/_ext/1703922222/usb_host_msd.o ../src/config/sam_d21_xpro/usb/src/usb_host_msd.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/1703922222/usb_host.o: ../src/config/sam_d21_xpro/usb/src/usb_host.c  .generated_files/flags/sam_d21_xpro/6aec8c2f230f154387223b2d256a08937fe8446f .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1703922222" 
	@${RM} ${OBJECTDIR}/_ext/1703922222/usb_host.o.d 
	@${RM} ${OBJECTDIR}/_ext/1703922222/usb_host.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1703922222/usb_host.o.d" -o ${OBJECTDIR}/_ext/1703922222/usb_host.o ../src/config/sam_d21_xpro/usb/src/usb_host.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/1703922222/usb_host_scsi.o: ../src/config/sam_d21_xpro/usb/src/usb_host_scsi.c  .generated_files/flags/sam_d21_xpro/5c8a0882d27b2fcd408d5e8bb481a9421ab60658 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1703922222" 
	@${RM} ${OBJECTDIR}/_ext/1703922222/usb_host_scsi.o.d 
	@${RM} ${OBJECTDIR}/_ext/1703922222/usb_host_scsi.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1703922222/usb_host_scsi.o.d" -o ${OBJECTDIR}/_ext/1703922222/usb_host_scsi.o ../src/config/sam_d21_xpro/usb/src/usb_host_scsi.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/128142748/initialization.o: ../src/config/sam_d21_xpro/initialization.c  .generated_files/flags/sam_d21_xpro/42f640974e9707faf81b844e27665aba95dfdb22 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/128142748" 
	@${RM} ${OBJECTDIR}/_ext/128142748/initialization.o.d 
	@${RM} ${OBJECTDIR}/_ext/128142748/initialization.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/128142748/initialization.o.d" -o ${OBJECTDIR}/_ext/128142748/initialization.o ../src/config/sam_d21_xpro/initialization.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/128142748/interrupts.o: ../src/config/sam_d21_xpro/interrupts.c  .generated_files/flags/sam_d21_xpro/9886afb5866d00f8a3b211492a5bed8ce872b8d2 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/128142748" 
	@${RM} ${OBJECTDIR}/_ext/128142748/interrupts.o.d 
	@${RM} ${OBJECTDIR}/_ext/128142748/interrupts.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/128142748/interrupts.o.d" -o ${OBJECTDIR}/_ext/128142748/interrupts.o ../src/config/sam_d21_xpro/interrupts.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/128142748/exceptions.o: ../src/config/sam_d21_xpro/exceptions.c  .generated_files/flags/sam_d21_xpro/6b78eb3fa006b243d6cfc0439f99eb6c8395c9be .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/128142748" 
	@${RM} ${OBJECTDIR}/_ext/128142748/exceptions.o.d 
	@${RM} ${OBJECTDIR}/_ext/128142748/exceptions.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/128142748/exceptions.o.d" -o ${OBJECTDIR}/_ext/128142748/exceptions.o ../src/config/sam_d21_xpro/exceptions.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/128142748/startup_xc32.o: ../src/config/sam_d21_xpro/startup_xc32.c  .generated_files/flags/sam_d21_xpro/9b6e68cece679f835472a2e9637d14f0a718240c .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/128142748" 
	@${RM} ${OBJECTDIR}/_ext/128142748/startup_xc32.o.d 
	@${RM} ${OBJECTDIR}/_ext/128142748/startup_xc32.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/128142748/startup_xc32.o.d" -o ${OBJECTDIR}/_ext/128142748/startup_xc32.o ../src/config/sam_d21_xpro/startup_xc32.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/128142748/libc_syscalls.o: ../src/config/sam_d21_xpro/libc_syscalls.c  .generated_files/flags/sam_d21_xpro/eace42f4925f1a6be5660a167ba4f285493427bc .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/128142748" 
	@${RM} ${OBJECTDIR}/_ext/128142748/libc_syscalls.o.d 
	@${RM} ${OBJECTDIR}/_ext/128142748/libc_syscalls.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/128142748/libc_syscalls.o.d" -o ${OBJECTDIR}/_ext/128142748/libc_syscalls.o ../src/config/sam_d21_xpro/libc_syscalls.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/128142748/tasks.o: ../src/config/sam_d21_xpro/tasks.c  .generated_files/flags/sam_d21_xpro/727dc1f90c0d5527a1a878e298a6f5fb728c8d41 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/128142748" 
	@${RM} ${OBJECTDIR}/_ext/128142748/tasks.o.d 
	@${RM} ${OBJECTDIR}/_ext/128142748/tasks.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/128142748/tasks.o.d" -o ${OBJECTDIR}/_ext/128142748/tasks.o ../src/config/sam_d21_xpro/tasks.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/128142748/usb_host_init_data.o: ../src/config/sam_d21_xpro/usb_host_init_data.c  .generated_files/flags/sam_d21_xpro/f8be808e1941a91577ef06ffd1d71a63a67cabc2 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/128142748" 
	@${RM} ${OBJECTDIR}/_ext/128142748/usb_host_init_data.o.d 
	@${RM} ${OBJECTDIR}/_ext/128142748/usb_host_init_data.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/128142748/usb_host_init_data.o.d" -o ${OBJECTDIR}/_ext/128142748/usb_host_init_data.o ../src/config/sam_d21_xpro/usb_host_init_data.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/1360937237/main.o: ../src/main.c  .generated_files/flags/sam_d21_xpro/66ed677510820fa0fe377d1522729b61d3775ec9 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1360937237" 
	@${RM} ${OBJECTDIR}/_ext/1360937237/main.o.d 
	@${RM} ${OBJECTDIR}/_ext/1360937237/main.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1360937237/main.o.d" -o ${OBJECTDIR}/_ext/1360937237/main.o ../src/main.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/1360937237/app.o: ../src/app.c  .generated_files/flags/sam_d21_xpro/c0e7edf080bc2e8385193f0722522eab403c5e07 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1360937237" 
	@${RM} ${OBJECTDIR}/_ext/1360937237/app.o.d 
	@${RM} ${OBJECTDIR}/_ext/1360937237/app.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE) -g -D__DEBUG -D__MPLAB_DEBUGGER_SNAP=1  -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1360937237/app.o.d" -o ${OBJECTDIR}/_ext/1360937237/app.o ../src/app.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
else
${OBJECTDIR}/_ext/1011596308/bsp.o: ../src/config/sam_d21_xpro/bsp/bsp.c  .generated_files/flags/sam_d21_xpro/29588485373968ba46869d5240c1afb27bc19d3b .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1011596308" 
	@${RM} ${OBJECTDIR}/_ext/1011596308/bsp.o.d 
	@${RM} ${OBJECTDIR}/_ext/1011596308/bsp.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1011596308/bsp.o.d" -o ${OBJECTDIR}/_ext/1011596308/bsp.o ../src/config/sam_d21_xpro/bsp/bsp.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/1912326381/drv_i2c.o: ../src/config/sam_d21_xpro/driver/i2c/src/drv_i2c.c  .generated_files/flags/sam_d21_xpro/ae1c8d2605f1c0bfb389fcd68ea0c040f26e7939 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1912326381" 
	@${RM} ${OBJECTDIR}/_ext/1912326381/drv_i2c.o.d 
	@${RM} ${OBJECTDIR}/_ext/1912326381/drv_i2c.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1912326381/drv_i2c.o.d" -o ${OBJECTDIR}/_ext/1912326381/drv_i2c.o ../src/config/sam_d21_xpro/driver/i2c/src/drv_i2c.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/283281740/drv_sdspi.o: ../src/config/sam_d21_xpro/driver/sdspi/src/drv_sdspi.c  .generated_files/flags/sam_d21_xpro/ccd742bb305a6779301d149466654fe339d4005b .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/283281740" 
	@${RM} ${OBJECTDIR}/_ext/283281740/drv_sdspi.o.d 
	@${RM} ${OBJECTDIR}/_ext/283281740/drv_sdspi.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/283281740/drv_sdspi.o.d" -o ${OBJECTDIR}/_ext/283281740/drv_sdspi.o ../src/config/sam_d21_xpro/driver/sdspi/src/drv_sdspi.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/283281740/drv_sdspi_driver_interface.o: ../src/config/sam_d21_xpro/driver/sdspi/src/drv_sdspi_driver_interface.c  .generated_files/flags/sam_d21_xpro/59cc1e817dc499fc1ddf16ec76a7dabf850d56ba .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/283281740" 
	@${RM} ${OBJECTDIR}/_ext/283281740/drv_sdspi_driver_interface.o.d 
	@${RM} ${OBJECTDIR}/_ext/283281740/drv_sdspi_driver_interface.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/283281740/drv_sdspi_driver_interface.o.d" -o ${OBJECTDIR}/_ext/283281740/drv_sdspi_driver_interface.o ../src/config/sam_d21_xpro/driver/sdspi/src/drv_sdspi_driver_interface.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/283281740/drv_sdspi_file_system.o: ../src/config/sam_d21_xpro/driver/sdspi/src/drv_sdspi_file_system.c  .generated_files/flags/sam_d21_xpro/bd783f0c7d1c526ffe4ebb4d1fd56192dd0cc8a8 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/283281740" 
	@${RM} ${OBJECTDIR}/_ext/283281740/drv_sdspi_file_system.o.d 
	@${RM} ${OBJECTDIR}/_ext/283281740/drv_sdspi_file_system.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/283281740/drv_sdspi_file_system.o.d" -o ${OBJECTDIR}/_ext/283281740/drv_sdspi_file_system.o ../src/config/sam_d21_xpro/driver/sdspi/src/drv_sdspi_file_system.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/153324325/drv_spi.o: ../src/config/sam_d21_xpro/driver/spi/src/drv_spi.c  .generated_files/flags/sam_d21_xpro/c912eaa2f2589cb838a506252256a4dca5cfa8e1 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/153324325" 
	@${RM} ${OBJECTDIR}/_ext/153324325/drv_spi.o.d 
	@${RM} ${OBJECTDIR}/_ext/153324325/drv_spi.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/153324325/drv_spi.o.d" -o ${OBJECTDIR}/_ext/153324325/drv_spi.o ../src/config/sam_d21_xpro/driver/spi/src/drv_spi.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/488633594/drv_usbfsv1.o: ../src/config/sam_d21_xpro/driver/usb/usbfsv1/src/drv_usbfsv1.c  .generated_files/flags/sam_d21_xpro/850a396f76fc68ea780d54d1b6b2590f5d48f39b .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/488633594" 
	@${RM} ${OBJECTDIR}/_ext/488633594/drv_usbfsv1.o.d 
	@${RM} ${OBJECTDIR}/_ext/488633594/drv_usbfsv1.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/488633594/drv_usbfsv1.o.d" -o ${OBJECTDIR}/_ext/488633594/drv_usbfsv1.o ../src/config/sam_d21_xpro/driver/usb/usbfsv1/src/drv_usbfsv1.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/488633594/drv_usbfsv1_host.o: ../src/config/sam_d21_xpro/driver/usb/usbfsv1/src/drv_usbfsv1_host.c  .generated_files/flags/sam_d21_xpro/ef13cb8a6c7077374ce7641cc4ed6e09658578ce .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/488633594" 
	@${RM} ${OBJECTDIR}/_ext/488633594/drv_usbfsv1_host.o.d 
	@${RM} ${OBJECTDIR}/_ext/488633594/drv_usbfsv1_host.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/488633594/drv_usbfsv1_host.o.d" -o ${OBJECTDIR}/_ext/488633594/drv_usbfsv1_host.o ../src/config/sam_d21_xpro/driver/usb/usbfsv1/src/drv_usbfsv1_host.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/2010548072/plib_adc.o: ../src/config/sam_d21_xpro/peripheral/adc/plib_adc.c  .generated_files/flags/sam_d21_xpro/ccd34605584ac8d9fefe9f33738547ea5c32deec .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/2010548072" 
	@${RM} ${OBJECTDIR}/_ext/2010548072/plib_adc.o.d 
	@${RM} ${OBJECTDIR}/_ext/2010548072/plib_adc.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/2010548072/plib_adc.o.d" -o ${OBJECTDIR}/_ext/2010548072/plib_adc.o ../src/config/sam_d21_xpro/peripheral/adc/plib_adc.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/600686086/plib_clock.o: ../src/config/sam_d21_xpro/peripheral/clock/plib_clock.c  .generated_files/flags/sam_d21_xpro/d292855b934f1e6efd22ed6465e23d9a3db76e20 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/600686086" 
	@${RM} ${OBJECTDIR}/_ext/600686086/plib_clock.o.d 
	@${RM} ${OBJECTDIR}/_ext/600686086/plib_clock.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/600686086/plib_clock.o.d" -o ${OBJECTDIR}/_ext/600686086/plib_clock.o ../src/config/sam_d21_xpro/peripheral/clock/plib_clock.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/2010544073/plib_eic.o: ../src/config/sam_d21_xpro/peripheral/eic/plib_eic.c  .generated_files/flags/sam_d21_xpro/346732f182f0dcf07669c03f744c361812a82433 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/2010544073" 
	@${RM} ${OBJECTDIR}/_ext/2010544073/plib_eic.o.d 
	@${RM} ${OBJECTDIR}/_ext/2010544073/plib_eic.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/2010544073/plib_eic.o.d" -o ${OBJECTDIR}/_ext/2010544073/plib_eic.o ../src/config/sam_d21_xpro/peripheral/eic/plib_eic.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/602835572/plib_evsys.o: ../src/config/sam_d21_xpro/peripheral/evsys/plib_evsys.c  .generated_files/flags/sam_d21_xpro/263221926e67cd84920ca8148856dadba6fc4130 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/602835572" 
	@${RM} ${OBJECTDIR}/_ext/602835572/plib_evsys.o.d 
	@${RM} ${OBJECTDIR}/_ext/602835572/plib_evsys.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/602835572/plib_evsys.o.d" -o ${OBJECTDIR}/_ext/602835572/plib_evsys.o ../src/config/sam_d21_xpro/peripheral/evsys/plib_evsys.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/2097924074/plib_nvic.o: ../src/config/sam_d21_xpro/peripheral/nvic/plib_nvic.c  .generated_files/flags/sam_d21_xpro/761566e31cb0f7a278c6ad0e29b48f9b4359b724 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/2097924074" 
	@${RM} ${OBJECTDIR}/_ext/2097924074/plib_nvic.o.d 
	@${RM} ${OBJECTDIR}/_ext/2097924074/plib_nvic.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/2097924074/plib_nvic.o.d" -o ${OBJECTDIR}/_ext/2097924074/plib_nvic.o ../src/config/sam_d21_xpro/peripheral/nvic/plib_nvic.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/1104193656/plib_nvmctrl.o: ../src/config/sam_d21_xpro/peripheral/nvmctrl/plib_nvmctrl.c  .generated_files/flags/sam_d21_xpro/bdd2949970d9bcfbd82e3eba3916cd1c3997d23a .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1104193656" 
	@${RM} ${OBJECTDIR}/_ext/1104193656/plib_nvmctrl.o.d 
	@${RM} ${OBJECTDIR}/_ext/1104193656/plib_nvmctrl.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1104193656/plib_nvmctrl.o.d" -o ${OBJECTDIR}/_ext/1104193656/plib_nvmctrl.o ../src/config/sam_d21_xpro/peripheral/nvmctrl/plib_nvmctrl.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/2097977225/plib_port.o: ../src/config/sam_d21_xpro/peripheral/port/plib_port.c  .generated_files/flags/sam_d21_xpro/5fa8bfcc99efb4ab9274f86d3958ba753e0c55e4 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/2097977225" 
	@${RM} ${OBJECTDIR}/_ext/2097977225/plib_port.o.d 
	@${RM} ${OBJECTDIR}/_ext/2097977225/plib_port.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/2097977225/plib_port.o.d" -o ${OBJECTDIR}/_ext/2097977225/plib_port.o ../src/config/sam_d21_xpro/peripheral/port/plib_port.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/1499407027/plib_sercom2_i2c_master.o: ../src/config/sam_d21_xpro/peripheral/sercom/i2c_master/plib_sercom2_i2c_master.c  .generated_files/flags/sam_d21_xpro/a95482f7998ee767cf726ddab2a1b99800a58d1c .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1499407027" 
	@${RM} ${OBJECTDIR}/_ext/1499407027/plib_sercom2_i2c_master.o.d 
	@${RM} ${OBJECTDIR}/_ext/1499407027/plib_sercom2_i2c_master.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1499407027/plib_sercom2_i2c_master.o.d" -o ${OBJECTDIR}/_ext/1499407027/plib_sercom2_i2c_master.o ../src/config/sam_d21_xpro/peripheral/sercom/i2c_master/plib_sercom2_i2c_master.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/1990641669/plib_sercom5_spi_master.o: ../src/config/sam_d21_xpro/peripheral/sercom/spi_master/plib_sercom5_spi_master.c  .generated_files/flags/sam_d21_xpro/d1c0ddbf96c064c2e733136ca86fb0fcd88c784b .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1990641669" 
	@${RM} ${OBJECTDIR}/_ext/1990641669/plib_sercom5_spi_master.o.d 
	@${RM} ${OBJECTDIR}/_ext/1990641669/plib_sercom5_spi_master.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1990641669/plib_sercom5_spi_master.o.d" -o ${OBJECTDIR}/_ext/1990641669/plib_sercom5_spi_master.o ../src/config/sam_d21_xpro/peripheral/sercom/spi_master/plib_sercom5_spi_master.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/1136425057/plib_sercom3_usart.o: ../src/config/sam_d21_xpro/peripheral/sercom/usart/plib_sercom3_usart.c  .generated_files/flags/sam_d21_xpro/e61f230e5825554788e17bcf7b36595d29cbe70e .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1136425057" 
	@${RM} ${OBJECTDIR}/_ext/1136425057/plib_sercom3_usart.o.d 
	@${RM} ${OBJECTDIR}/_ext/1136425057/plib_sercom3_usart.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1136425057/plib_sercom3_usart.o.d" -o ${OBJECTDIR}/_ext/1136425057/plib_sercom3_usart.o ../src/config/sam_d21_xpro/peripheral/sercom/usart/plib_sercom3_usart.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/1136425057/plib_sercom0_usart.o: ../src/config/sam_d21_xpro/peripheral/sercom/usart/plib_sercom0_usart.c  .generated_files/flags/sam_d21_xpro/6444a3a0004fbd478e39e78b8824e3255a7a03e0 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1136425057" 
	@${RM} ${OBJECTDIR}/_ext/1136425057/plib_sercom0_usart.o.d 
	@${RM} ${OBJECTDIR}/_ext/1136425057/plib_sercom0_usart.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1136425057/plib_sercom0_usart.o.d" -o ${OBJECTDIR}/_ext/1136425057/plib_sercom0_usart.o ../src/config/sam_d21_xpro/peripheral/sercom/usart/plib_sercom0_usart.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/869718558/plib_systick.o: ../src/config/sam_d21_xpro/peripheral/systick/plib_systick.c  .generated_files/flags/sam_d21_xpro/9de48a87c50155f8a9f8faff2cf1f0d4863f19e5 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/869718558" 
	@${RM} ${OBJECTDIR}/_ext/869718558/plib_systick.o.d 
	@${RM} ${OBJECTDIR}/_ext/869718558/plib_systick.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/869718558/plib_systick.o.d" -o ${OBJECTDIR}/_ext/869718558/plib_systick.o ../src/config/sam_d21_xpro/peripheral/systick/plib_systick.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/2010529844/plib_tcc0.o: ../src/config/sam_d21_xpro/peripheral/tcc/plib_tcc0.c  .generated_files/flags/sam_d21_xpro/c07fe49378cabc84ddf6ba82ee9d05a445a116c8 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/2010529844" 
	@${RM} ${OBJECTDIR}/_ext/2010529844/plib_tcc0.o.d 
	@${RM} ${OBJECTDIR}/_ext/2010529844/plib_tcc0.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/2010529844/plib_tcc0.o.d" -o ${OBJECTDIR}/_ext/2010529844/plib_tcc0.o ../src/config/sam_d21_xpro/peripheral/tcc/plib_tcc0.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/1497164574/xc32_monitor.o: ../src/config/sam_d21_xpro/stdio/xc32_monitor.c  .generated_files/flags/sam_d21_xpro/2614559f3f918f37490a137d557be6f303cd537f .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1497164574" 
	@${RM} ${OBJECTDIR}/_ext/1497164574/xc32_monitor.o.d 
	@${RM} ${OBJECTDIR}/_ext/1497164574/xc32_monitor.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1497164574/xc32_monitor.o.d" -o ${OBJECTDIR}/_ext/1497164574/xc32_monitor.o ../src/config/sam_d21_xpro/stdio/xc32_monitor.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/2025987491/sys_dma.o: ../src/config/sam_d21_xpro/system/dma/sys_dma.c  .generated_files/flags/sam_d21_xpro/1ed84c4c27cfb833cdb0885b87fcc04d6e5d83d5 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/2025987491" 
	@${RM} ${OBJECTDIR}/_ext/2025987491/sys_dma.o.d 
	@${RM} ${OBJECTDIR}/_ext/2025987491/sys_dma.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/2025987491/sys_dma.o.d" -o ${OBJECTDIR}/_ext/2025987491/sys_dma.o ../src/config/sam_d21_xpro/system/dma/sys_dma.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/1595845021/ff.o: ../src/config/sam_d21_xpro/system/fs/fat_fs/file_system/ff.c  .generated_files/flags/sam_d21_xpro/f3f1b4634336f66b173e563aaebb07b3b23e6d26 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1595845021" 
	@${RM} ${OBJECTDIR}/_ext/1595845021/ff.o.d 
	@${RM} ${OBJECTDIR}/_ext/1595845021/ff.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1595845021/ff.o.d" -o ${OBJECTDIR}/_ext/1595845021/ff.o ../src/config/sam_d21_xpro/system/fs/fat_fs/file_system/ff.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/1595845021/ffunicode.o: ../src/config/sam_d21_xpro/system/fs/fat_fs/file_system/ffunicode.c  .generated_files/flags/sam_d21_xpro/6c4523ca6f02bd487241d9f10cbb3536ae122487 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1595845021" 
	@${RM} ${OBJECTDIR}/_ext/1595845021/ffunicode.o.d 
	@${RM} ${OBJECTDIR}/_ext/1595845021/ffunicode.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1595845021/ffunicode.o.d" -o ${OBJECTDIR}/_ext/1595845021/ffunicode.o ../src/config/sam_d21_xpro/system/fs/fat_fs/file_system/ffunicode.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/337303764/diskio.o: ../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access/diskio.c  .generated_files/flags/sam_d21_xpro/379f68f774d5eff4dcdda3f12f462eaaa5eb31a7 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/337303764" 
	@${RM} ${OBJECTDIR}/_ext/337303764/diskio.o.d 
	@${RM} ${OBJECTDIR}/_ext/337303764/diskio.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/337303764/diskio.o.d" -o ${OBJECTDIR}/_ext/337303764/diskio.o ../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access/diskio.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/920642281/sys_fs.o: ../src/config/sam_d21_xpro/system/fs/src/sys_fs.c  .generated_files/flags/sam_d21_xpro/304cf0a457aac14c4061548ab7c6da8b2fae0837 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/920642281" 
	@${RM} ${OBJECTDIR}/_ext/920642281/sys_fs.o.d 
	@${RM} ${OBJECTDIR}/_ext/920642281/sys_fs.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/920642281/sys_fs.o.d" -o ${OBJECTDIR}/_ext/920642281/sys_fs.o ../src/config/sam_d21_xpro/system/fs/src/sys_fs.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/920642281/sys_fs_media_manager.o: ../src/config/sam_d21_xpro/system/fs/src/sys_fs_media_manager.c  .generated_files/flags/sam_d21_xpro/3ee3fe335461c94b09ad4e24bc70e81245fcb255 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/920642281" 
	@${RM} ${OBJECTDIR}/_ext/920642281/sys_fs_media_manager.o.d 
	@${RM} ${OBJECTDIR}/_ext/920642281/sys_fs_media_manager.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/920642281/sys_fs_media_manager.o.d" -o ${OBJECTDIR}/_ext/920642281/sys_fs_media_manager.o ../src/config/sam_d21_xpro/system/fs/src/sys_fs_media_manager.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/920642281/sys_fs_fat_interface.o: ../src/config/sam_d21_xpro/system/fs/src/sys_fs_fat_interface.c  .generated_files/flags/sam_d21_xpro/ee9ec49d762700d18be360cdb345aa45bd92926c .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/920642281" 
	@${RM} ${OBJECTDIR}/_ext/920642281/sys_fs_fat_interface.o.d 
	@${RM} ${OBJECTDIR}/_ext/920642281/sys_fs_fat_interface.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/920642281/sys_fs_fat_interface.o.d" -o ${OBJECTDIR}/_ext/920642281/sys_fs_fat_interface.o ../src/config/sam_d21_xpro/system/fs/src/sys_fs_fat_interface.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/189042961/sys_int.o: ../src/config/sam_d21_xpro/system/int/src/sys_int.c  .generated_files/flags/sam_d21_xpro/171f9aa43738ab789eb7184ce4f91249801cfa3f .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/189042961" 
	@${RM} ${OBJECTDIR}/_ext/189042961/sys_int.o.d 
	@${RM} ${OBJECTDIR}/_ext/189042961/sys_int.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/189042961/sys_int.o.d" -o ${OBJECTDIR}/_ext/189042961/sys_int.o ../src/config/sam_d21_xpro/system/int/src/sys_int.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/130570711/sys_time.o: ../src/config/sam_d21_xpro/system/time/src/sys_time.c  .generated_files/flags/sam_d21_xpro/d21beefacaf52328e881c9d6b3ccab5a50dab6cd .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/130570711" 
	@${RM} ${OBJECTDIR}/_ext/130570711/sys_time.o.d 
	@${RM} ${OBJECTDIR}/_ext/130570711/sys_time.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/130570711/sys_time.o.d" -o ${OBJECTDIR}/_ext/130570711/sys_time.o ../src/config/sam_d21_xpro/system/time/src/sys_time.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/1703922222/usb_host_msd.o: ../src/config/sam_d21_xpro/usb/src/usb_host_msd.c  .generated_files/flags/sam_d21_xpro/7c3ffd16c3ce6ed95e0538639f892656874e59 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1703922222" 
	@${RM} ${OBJECTDIR}/_ext/1703922222/usb_host_msd.o.d 
	@${RM} ${OBJECTDIR}/_ext/1703922222/usb_host_msd.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1703922222/usb_host_msd.o.d" -o ${OBJECTDIR}/_ext/1703922222/usb_host_msd.o ../src/config/sam_d21_xpro/usb/src/usb_host_msd.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/1703922222/usb_host.o: ../src/config/sam_d21_xpro/usb/src/usb_host.c  .generated_files/flags/sam_d21_xpro/a65aaace4f476f1d169ca6f3ea98e0d16cd73508 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1703922222" 
	@${RM} ${OBJECTDIR}/_ext/1703922222/usb_host.o.d 
	@${RM} ${OBJECTDIR}/_ext/1703922222/usb_host.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1703922222/usb_host.o.d" -o ${OBJECTDIR}/_ext/1703922222/usb_host.o ../src/config/sam_d21_xpro/usb/src/usb_host.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/1703922222/usb_host_scsi.o: ../src/config/sam_d21_xpro/usb/src/usb_host_scsi.c  .generated_files/flags/sam_d21_xpro/b23380d2f5ec89f89c98a45019baa22400fae48d .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1703922222" 
	@${RM} ${OBJECTDIR}/_ext/1703922222/usb_host_scsi.o.d 
	@${RM} ${OBJECTDIR}/_ext/1703922222/usb_host_scsi.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1703922222/usb_host_scsi.o.d" -o ${OBJECTDIR}/_ext/1703922222/usb_host_scsi.o ../src/config/sam_d21_xpro/usb/src/usb_host_scsi.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/128142748/initialization.o: ../src/config/sam_d21_xpro/initialization.c  .generated_files/flags/sam_d21_xpro/79f51f9f739f5c029371a00027f6c970d9a820b9 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/128142748" 
	@${RM} ${OBJECTDIR}/_ext/128142748/initialization.o.d 
	@${RM} ${OBJECTDIR}/_ext/128142748/initialization.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/128142748/initialization.o.d" -o ${OBJECTDIR}/_ext/128142748/initialization.o ../src/config/sam_d21_xpro/initialization.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/128142748/interrupts.o: ../src/config/sam_d21_xpro/interrupts.c  .generated_files/flags/sam_d21_xpro/e40da4c75528f65d6df7422d3cd83befa9f4ca49 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/128142748" 
	@${RM} ${OBJECTDIR}/_ext/128142748/interrupts.o.d 
	@${RM} ${OBJECTDIR}/_ext/128142748/interrupts.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/128142748/interrupts.o.d" -o ${OBJECTDIR}/_ext/128142748/interrupts.o ../src/config/sam_d21_xpro/interrupts.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/128142748/exceptions.o: ../src/config/sam_d21_xpro/exceptions.c  .generated_files/flags/sam_d21_xpro/e0a5d33616008708b37584e667883af12d78d306 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/128142748" 
	@${RM} ${OBJECTDIR}/_ext/128142748/exceptions.o.d 
	@${RM} ${OBJECTDIR}/_ext/128142748/exceptions.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/128142748/exceptions.o.d" -o ${OBJECTDIR}/_ext/128142748/exceptions.o ../src/config/sam_d21_xpro/exceptions.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/128142748/startup_xc32.o: ../src/config/sam_d21_xpro/startup_xc32.c  .generated_files/flags/sam_d21_xpro/d409fa64c3cc3378cc7acd25e7d7d3d93e843187 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/128142748" 
	@${RM} ${OBJECTDIR}/_ext/128142748/startup_xc32.o.d 
	@${RM} ${OBJECTDIR}/_ext/128142748/startup_xc32.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/128142748/startup_xc32.o.d" -o ${OBJECTDIR}/_ext/128142748/startup_xc32.o ../src/config/sam_d21_xpro/startup_xc32.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/128142748/libc_syscalls.o: ../src/config/sam_d21_xpro/libc_syscalls.c  .generated_files/flags/sam_d21_xpro/98522f067140a6f1e241ac26f2d426007fb49d20 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/128142748" 
	@${RM} ${OBJECTDIR}/_ext/128142748/libc_syscalls.o.d 
	@${RM} ${OBJECTDIR}/_ext/128142748/libc_syscalls.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/128142748/libc_syscalls.o.d" -o ${OBJECTDIR}/_ext/128142748/libc_syscalls.o ../src/config/sam_d21_xpro/libc_syscalls.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/128142748/tasks.o: ../src/config/sam_d21_xpro/tasks.c  .generated_files/flags/sam_d21_xpro/73e3c81c41e809ac33f9bdb5c8f545c65ea6fed4 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/128142748" 
	@${RM} ${OBJECTDIR}/_ext/128142748/tasks.o.d 
	@${RM} ${OBJECTDIR}/_ext/128142748/tasks.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/128142748/tasks.o.d" -o ${OBJECTDIR}/_ext/128142748/tasks.o ../src/config/sam_d21_xpro/tasks.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/128142748/usb_host_init_data.o: ../src/config/sam_d21_xpro/usb_host_init_data.c  .generated_files/flags/sam_d21_xpro/58d1535e3f18394309b4e54680ae789161664c51 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/128142748" 
	@${RM} ${OBJECTDIR}/_ext/128142748/usb_host_init_data.o.d 
	@${RM} ${OBJECTDIR}/_ext/128142748/usb_host_init_data.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/128142748/usb_host_init_data.o.d" -o ${OBJECTDIR}/_ext/128142748/usb_host_init_data.o ../src/config/sam_d21_xpro/usb_host_init_data.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/1360937237/main.o: ../src/main.c  .generated_files/flags/sam_d21_xpro/614d6a91da79f5ef0601df547350e5fc93cf755a .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1360937237" 
	@${RM} ${OBJECTDIR}/_ext/1360937237/main.o.d 
	@${RM} ${OBJECTDIR}/_ext/1360937237/main.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1360937237/main.o.d" -o ${OBJECTDIR}/_ext/1360937237/main.o ../src/main.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
${OBJECTDIR}/_ext/1360937237/app.o: ../src/app.c  .generated_files/flags/sam_d21_xpro/9f18258f4ec66c1a5ec90e3398099a2b1f195ab3 .generated_files/flags/sam_d21_xpro/da39a3ee5e6b4b0d3255bfef95601890afd80709
	@${MKDIR} "${OBJECTDIR}/_ext/1360937237" 
	@${RM} ${OBJECTDIR}/_ext/1360937237/app.o.d 
	@${RM} ${OBJECTDIR}/_ext/1360937237/app.o 
	${MP_CC}  $(MP_EXTRA_CC_PRE)  -g -x c -c -mprocessor=$(MP_PROCESSOR_OPTION)  -ffunction-sections -fdata-sections -O1 -fno-common -I"../src" -I"../src/config/sam_d21_xpro" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/file_system" -I"../src/config/sam_d21_xpro/system/fs/fat_fs/hardware_access" -I"../src/packs/ATSAMD21J18A_DFP" -I"../src/packs/CMSIS/" -I"../src/packs/CMSIS/CMSIS/Core/Include" -Wall -MP -MMD -MF "${OBJECTDIR}/_ext/1360937237/app.o.d" -o ${OBJECTDIR}/_ext/1360937237/app.o ../src/app.c    -DXPRJ_sam_d21_xpro=$(CND_CONF)    $(COMPARISON_BUILD)  -Wformat=2 -Wundef -Wshadow -Wpointer-arith -Wbad-function-cast -Wwrite-strings -Waggregate-return -Wstrict-prototypes -Wno-deprecated-declarations -Wredundant-decls -Wnested-externs -Winline -Wlong-long -Wunreachable-code -Wmissing-noreturn -Werror-implicit-function-declaration -Wfloat-equal  -mdfp="${DFP_DIR}/samd21a" ${PACK_COMMON_OPTIONS} 
	
endif

# ------------------------------------------------------------------------------------
# Rules for buildStep: compileCPP
ifeq ($(TYPE_IMAGE), DEBUG_RUN)
else
endif

# ------------------------------------------------------------------------------------
# Rules for buildStep: createResponseFiles
ifeq ($(TYPE_IMAGE), DEBUG_RUN)
nbproject/$(CND_CONF).$(IMAGE_TYPE):   nbproject/Makefile-${CND_CONF}.mk    ../src/config/sam_d21_xpro/ATSAMD21J18A.ld
		@cmd /C "gnuecho -n "$(MP_EXTRA_LD_PRE) " > nbproject/sam_d21_xpro.debug"
	@cmd /C "gnuecho -n "-g -D__MPLAB_DEBUGGER_SNAP=1 " >> nbproject/sam_d21_xpro.debug"
	@cmd /C "gnuecho -n "-mprocessor=$(MP_PROCESSOR_OPTION) " >> nbproject/sam_d21_xpro.debug"
	@cmd /C "gnuecho -n "-mno-device-startup-code " >> nbproject/sam_d21_xpro.debug"
	@cmd /C "gnuecho -n "-o ${DISTDIR}/sam_d21_xpro.X.${IMAGE_TYPE}.${OUTPUT_SUFFIX} " >> nbproject/sam_d21_xpro.debug"
	@cmd /C "gnuecho -n "${OBJECTDIR}/_ext/1011596308/bsp.o ${OBJECTDIR}/_ext/1912326381/drv_i2c.o ${OBJECTDIR}/_ext/283281740/drv_sdspi.o ${OBJECTDIR}/_ext/283281740/drv_sdspi_driver_interface.o ${OBJECTDIR}/_ext/283281740/drv_sdspi_file_system.o ${OBJECTDIR}/_ext/153324325/drv_spi.o ${OBJECTDIR}/_ext/488633594/drv_usbfsv1.o ${OBJECTDIR}/_ext/488633594/drv_usbfsv1_host.o ${OBJECTDIR}/_ext/2010548072/plib_adc.o ${OBJECTDIR}/_ext/600686086/plib_clock.o ${OBJECTDIR}/_ext/2010544073/plib_eic.o ${OBJECTDIR}/_ext/602835572/plib_evsys.o " >> nbproject/sam_d21_xpro.debug"
	@cmd /C "gnuecho -n "${OBJECTDIR}/_ext/2097924074/plib_nvic.o ${OBJECTDIR}/_ext/1104193656/plib_nvmctrl.o ${OBJECTDIR}/_ext/2097977225/plib_port.o ${OBJECTDIR}/_ext/1499407027/plib_sercom2_i2c_master.o ${OBJECTDIR}/_ext/1990641669/plib_sercom5_spi_master.o ${OBJECTDIR}/_ext/1136425057/plib_sercom3_usart.o ${OBJECTDIR}/_ext/1136425057/plib_sercom0_usart.o ${OBJECTDIR}/_ext/869718558/plib_systick.o ${OBJECTDIR}/_ext/2010529844/plib_tcc0.o ${OBJECTDIR}/_ext/1497164574/xc32_monitor.o ${OBJECTDIR}/_ext/2025987491/sys_dma.o " >> nbproject/sam_d21_xpro.debug"
	@cmd /C "gnuecho -n "${OBJECTDIR}/_ext/1595845021/ff.o ${OBJECTDIR}/_ext/1595845021/ffunicode.o ${OBJECTDIR}/_ext/337303764/diskio.o ${OBJECTDIR}/_ext/920642281/sys_fs.o ${OBJECTDIR}/_ext/920642281/sys_fs_media_manager.o ${OBJECTDIR}/_ext/920642281/sys_fs_fat_interface.o ${OBJECTDIR}/_ext/189042961/sys_int.o ${OBJECTDIR}/_ext/130570711/sys_time.o ${OBJECTDIR}/_ext/1703922222/usb_host_msd.o ${OBJECTDIR}/_ext/1703922222/usb_host.o ${OBJECTDIR}/_ext/1703922222/usb_host_scsi.o ${OBJECTDIR}/_ext/128142748/initialization.o " >> nbproject/sam_d21_xpro.debug"
	@cmd /C "gnuecho -n "${OBJECTDIR}/_ext/128142748/interrupts.o ${OBJECTDIR}/_ext/128142748/exceptions.o ${OBJECTDIR}/_ext/128142748/startup_xc32.o ${OBJECTDIR}/_ext/128142748/libc_syscalls.o ${OBJECTDIR}/_ext/128142748/tasks.o ${OBJECTDIR}/_ext/128142748/usb_host_init_data.o ${OBJECTDIR}/_ext/1360937237/main.o ${OBJECTDIR}/_ext/1360937237/app.o " >> nbproject/sam_d21_xpro.debug"
	@cmd /C "gnuecho -n "-DXPRJ_sam_d21_xpro=$(CND_CONF) " >> nbproject/sam_d21_xpro.debug"
	@cmd /C "gnuecho -n "" >> nbproject/sam_d21_xpro.debug"
	@cmd /C "gnuecho -n " -Wl,--defsym=__MPLAB_BUILD=1" >> nbproject/sam_d21_xpro.debug"
	@cmd /C "gnuecho -n "$(MP_EXTRA_LD_POST)" >> nbproject/sam_d21_xpro.debug"
	@cmd /C "gnuecho -n "$(MP_LINKER_FILE_OPTION)" >> nbproject/sam_d21_xpro.debug"
	@cmd /C "gnuecho -n ",--defsym=__ICD2RAM=1" >> nbproject/sam_d21_xpro.debug"
	@cmd /C "gnuecho -n ",--defsym=__MPLAB_DEBUG=1,--defsym=__DEBUG=1,--defsym=__MPLAB_DEBUGGER_SNAP=1" >> nbproject/sam_d21_xpro.debug"
	@cmd /C "gnuecho -n ",--defsym=_min_heap_size=512,--gc-sections,-Map=\"${DISTDIR}/${PROJECTNAME}.${IMAGE_TYPE}.map\"" >> nbproject/sam_d21_xpro.debug"
	@cmd /C "gnuecho -n ",--memorysummary,${DISTDIR}/memoryfile.xml" >> nbproject/sam_d21_xpro.debug"
	@cmd /C "gnuecho -n "" >> nbproject/sam_d21_xpro.debug"
	@cmd /C "gnuecho -n " -mdfp=\"${DFP_DIR}/samd21a\"" >> nbproject/sam_d21_xpro.debug"

	
else
nbproject/$(CND_CONF).$(IMAGE_TYPE):   nbproject/Makefile-${CND_CONF}.mk   ../src/config/sam_d21_xpro/ATSAMD21J18A.ld
		@cmd /C "gnuecho -n "$(MP_EXTRA_LD_PRE) " > nbproject/sam_d21_xpro.production"
	@cmd /C "gnuecho -n "-mprocessor=$(MP_PROCESSOR_OPTION) " >> nbproject/sam_d21_xpro.production"
	@cmd /C "gnuecho -n "-mno-device-startup-code " >> nbproject/sam_d21_xpro.production"
	@cmd /C "gnuecho -n "-o ${DISTDIR}/sam_d21_xpro.X.${IMAGE_TYPE}.${DEBUGGABLE_SUFFIX} " >> nbproject/sam_d21_xpro.production"
	@cmd /C "gnuecho -n "${OBJECTDIR}/_ext/1011596308/bsp.o ${OBJECTDIR}/_ext/1912326381/drv_i2c.o ${OBJECTDIR}/_ext/283281740/drv_sdspi.o ${OBJECTDIR}/_ext/283281740/drv_sdspi_driver_interface.o ${OBJECTDIR}/_ext/283281740/drv_sdspi_file_system.o ${OBJECTDIR}/_ext/153324325/drv_spi.o ${OBJECTDIR}/_ext/488633594/drv_usbfsv1.o ${OBJECTDIR}/_ext/488633594/drv_usbfsv1_host.o ${OBJECTDIR}/_ext/2010548072/plib_adc.o ${OBJECTDIR}/_ext/600686086/plib_clock.o ${OBJECTDIR}/_ext/2010544073/plib_eic.o ${OBJECTDIR}/_ext/602835572/plib_evsys.o " >> nbproject/sam_d21_xpro.production"
	@cmd /C "gnuecho -n "${OBJECTDIR}/_ext/2097924074/plib_nvic.o ${OBJECTDIR}/_ext/1104193656/plib_nvmctrl.o ${OBJECTDIR}/_ext/2097977225/plib_port.o ${OBJECTDIR}/_ext/1499407027/plib_sercom2_i2c_master.o ${OBJECTDIR}/_ext/1990641669/plib_sercom5_spi_master.o ${OBJECTDIR}/_ext/1136425057/plib_sercom3_usart.o ${OBJECTDIR}/_ext/1136425057/plib_sercom0_usart.o ${OBJECTDIR}/_ext/869718558/plib_systick.o ${OBJECTDIR}/_ext/2010529844/plib_tcc0.o ${OBJECTDIR}/_ext/1497164574/xc32_monitor.o ${OBJECTDIR}/_ext/2025987491/sys_dma.o " >> nbproject/sam_d21_xpro.production"
	@cmd /C "gnuecho -n "${OBJECTDIR}/_ext/1595845021/ff.o ${OBJECTDIR}/_ext/1595845021/ffunicode.o ${OBJECTDIR}/_ext/337303764/diskio.o ${OBJECTDIR}/_ext/920642281/sys_fs.o ${OBJECTDIR}/_ext/920642281/sys_fs_media_manager.o ${OBJECTDIR}/_ext/920642281/sys_fs_fat_interface.o ${OBJECTDIR}/_ext/189042961/sys_int.o ${OBJECTDIR}/_ext/130570711/sys_time.o ${OBJECTDIR}/_ext/1703922222/usb_host_msd.o ${OBJECTDIR}/_ext/1703922222/usb_host.o ${OBJECTDIR}/_ext/1703922222/usb_host_scsi.o ${OBJECTDIR}/_ext/128142748/initialization.o " >> nbproject/sam_d21_xpro.production"
	@cmd /C "gnuecho -n "${OBJECTDIR}/_ext/128142748/interrupts.o ${OBJECTDIR}/_ext/128142748/exceptions.o ${OBJECTDIR}/_ext/128142748/startup_xc32.o ${OBJECTDIR}/_ext/128142748/libc_syscalls.o ${OBJECTDIR}/_ext/128142748/tasks.o ${OBJECTDIR}/_ext/128142748/usb_host_init_data.o ${OBJECTDIR}/_ext/1360937237/main.o ${OBJECTDIR}/_ext/1360937237/app.o " >> nbproject/sam_d21_xpro.production"
	@cmd /C "gnuecho -n "-DXPRJ_sam_d21_xpro=$(CND_CONF) " >> nbproject/sam_d21_xpro.production"
	@cmd /C "gnuecho -n "" >> nbproject/sam_d21_xpro.production"
	@cmd /C "gnuecho -n " -Wl,--defsym=__MPLAB_BUILD=1" >> nbproject/sam_d21_xpro.production"
	@cmd /C "gnuecho -n "$(MP_EXTRA_LD_POST)" >> nbproject/sam_d21_xpro.production"
	@cmd /C "gnuecho -n "$(MP_LINKER_FILE_OPTION)" >> nbproject/sam_d21_xpro.production"
	@cmd /C "gnuecho -n "" >> nbproject/sam_d21_xpro.production"
	@cmd /C "gnuecho -n "" >> nbproject/sam_d21_xpro.production"
	@cmd /C "gnuecho -n ",--defsym=_min_heap_size=512,--gc-sections,-Map=\"${DISTDIR}/${PROJECTNAME}.${IMAGE_TYPE}.map\"" >> nbproject/sam_d21_xpro.production"
	@cmd /C "gnuecho -n ",--memorysummary,${DISTDIR}/memoryfile.xml" >> nbproject/sam_d21_xpro.production"
	@cmd /C "gnuecho -n "" >> nbproject/sam_d21_xpro.production"
	@cmd /C "gnuecho -n " -mdfp=\"${DFP_DIR}/samd21a\"" >> nbproject/sam_d21_xpro.production"

	
endif

# ------------------------------------------------------------------------------------
# Rules for buildStep: linkWithResponseFile
ifeq ($(TYPE_IMAGE), DEBUG_RUN)
${DISTDIR}/sam_d21_xpro.X.${IMAGE_TYPE}.${OUTPUT_SUFFIX}: ${OBJECTFILES} nbproject/$(CND_CONF).$(IMAGE_TYPE)  nbproject/Makefile-${CND_CONF}.mk    ../src/config/sam_d21_xpro/ATSAMD21J18A.ld
	@${MKDIR} ${DISTDIR} 
	${MP_CC}  @nbproject/$(CND_CONF).$(IMAGE_TYPE) 
	
else
${DISTDIR}/sam_d21_xpro.X.${IMAGE_TYPE}.${OUTPUT_SUFFIX}: ${OBJECTFILES} nbproject/$(CND_CONF).$(IMAGE_TYPE)  nbproject/Makefile-${CND_CONF}.mk   ../src/config/sam_d21_xpro/ATSAMD21J18A.ld
	@${MKDIR} ${DISTDIR} 
	${MP_CC}  @nbproject/$(CND_CONF).$(IMAGE_TYPE) 
	${MP_CC_DIR}\\xc32-bin2hex ${DISTDIR}/sam_d21_xpro.X.${IMAGE_TYPE}.${DEBUGGABLE_SUFFIX} 
endif


# Subprojects
.build-subprojects:


# Subprojects
.clean-subprojects:

# Clean Targets
.clean-conf: ${CLEAN_SUBPROJECTS}
	${RM} -r ${OBJECTDIR}
	${RM} -r ${DISTDIR}

# Enable dependency checking
.dep.inc: .depcheck-impl

DEPFILES=$(wildcard ${POSSIBLE_DEPFILES})
ifneq (${DEPFILES},)
include ${DEPFILES}
endif
