#!/bin/bash

# Git Installation Script for Linux

echo "Starting Git installation for Linux..."

# Check if Git is already installed
if command -v git &> /dev/null
then
    echo "Git is already installed!"
    echo "Git version: $(git --version)"
    exit 0
fi

distro=$(grep '^ID=' /etc/os-release | cut -d= -f2 | tr -d '"')

echo "Detected Linux distribution: $distro"

# Install Git based on the distribution
if [ "$distro" = "ubuntu" ] || [ "$distro" = "debian" ]; then
    echo "Installing Git using apt..."
    sudo apt update
    sudo apt install -y git
    
elif [ "$distro" = "fedora" ] || [ "$distro" = "rhel" ] || [ "$distro" = "centos" ]; then
    echo "Installing Git using dnf/yum..."
    if command -v dnf &> /dev/null; then
        sudo dnf install -y git
    else
        sudo yum install -y git
    fi
    
elif [ "$distro" = "arch" ]; then
    echo "Installing Git using pacman..."
    sudo pacman -Sy --noconfirm git
    
else
    echo "Unsupported distribution: $distro"
    exit 1
fi

# Verify Git installation
if command -v git &> /dev/null
then
    echo "Git has been successfully installed!"
    echo "Git version: $(git --version)"
else
    echo "Error: Git installation failed."
    exit 1
fi

echo "Git installation complete!"
