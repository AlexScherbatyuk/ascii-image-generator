# ASCII Image Generator - Simplified Makefile

# Variables
VENV = venv
PYTHON = $(VENV)/bin/python
SCRIPT = src/ascii-image-generator/ascii-gen.py

# Default target
.PHONY: help
help: ## Show this help message
	@echo "ASCII Image Generator - Available Commands:"
	@echo ""
	@echo "  make run                    # Run with default settings"
	@echo "  make install                # Install dependencies"
	@echo "  make clean                  # Clean output files"
	@echo ""
	@echo "Parameters (same as Python script):"
	@echo "  IMAGE=path/to/image.png     # Input image file"
	@echo "  LINES=2                     # Cut every nth line (0=no cutting)"
	@echo "  OUTPUT=output.txt           # Output file path"
	@echo "  MASK=1|2|3                  # ASCII mask: 1=detailed, 2=classic, 3=alternative"
	@echo "  CUSTOM_MASK=\"@#*\"          # Custom ASCII characters (max 10)"
	@echo ""
	@echo "Examples:"
	@echo "  make run IMAGE=my.png MASK=2 LINES=2 OUTPUT=result.txt"
	@echo "  make run CUSTOM_MASK=\"1234567890\" OUTPUT=custom.txt"

.PHONY: install
install: ## Install dependencies
	@echo "Installing dependencies..."
	python3 -m venv $(VENV)
	$(PYTHON) -m pip install --upgrade pip
	$(PYTHON) -m pip install pillow numpy pyperclip
	@echo "Installation complete!"

.PHONY: run
run: ## Run ASCII generator with parameters
	@echo "Running ASCII image generator..."
	$(PYTHON) $(SCRIPT) \
		$(if $(IMAGE),-i $(IMAGE)) \
		$(if $(LINES),-l $(LINES)) \
		$(if $(OUTPUT),-o $(OUTPUT)) \
		$(if $(MASK),-m $(MASK)) \
		$(if $(CUSTOM_MASK),-cm "$(CUSTOM_MASK)")

.PHONY: clean
clean: ## Clean output files
	@echo "Cleaning output files..."
	rm -f *.txt
	@echo "Clean complete!"

.PHONY: check
check: ## Check installation
	@if [ -d "$(VENV)" ]; then \
		echo "✓ Virtual environment exists"; \
		$(PYTHON) -c "import PIL, numpy, pyperclip; print('✓ All dependencies installed')"; \
	else \
		echo "✗ Run 'make install' first"; \
	fi