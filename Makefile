# Makefile
TEST ?= test_uart_1
MODULE := $(basename $(notdir $(TEST)))
TOPLEVEL=mkSoc
TOPLEVEL_LANG=verilog
VERILOG_SOURCES=$(wildcard verilog_core/*.v)

export MODULE
export TOPLEVEL
export TOPLEVEL_LANG
export VERILOG_SOURCES

SIM=icarus

.PHONY: run
run:
	"make" -f $(shell cocotb-config --makefiles)/Makefile.sim SIM=$(SIM) TOPLEVEL_LANG=$(TOPLEVEL_LANG) \
		MODULE=$(MODULE) TOPLEVEL=$(TOPLEVEL) VERILOG_SOURCES="$(VERILOG_SOURCES)"

