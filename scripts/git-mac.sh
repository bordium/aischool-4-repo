#!/bin/bash
set -euo pipefail

# Git Installation Script for macOS
# This script installs Git on macOS using Homebrew

echo "Starting Git installation for macOS..."

if [[ "$(uname)" != "Darwin" ]]; then
    echo "This script is for macOS only."
    exit 1
fi

# Check if Homebrew is installed
if command -v brew &> /dev/null
then
    echo "Homebrew is installed."
else
    echo "Homebrew is not installed. Installing Homebrew first..."
    # Install Homebrew
    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
    if [[ $(uname -m) == 'arm64' ]]; then
        echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile
        eval "$(/opt/homebrew/bin/brew shellenv)"
    elif [[ -x /usr/local/bin/brew ]]; then
        echo 'eval "$(/usr/local/bin/brew shellenv)"' >> ~/.zprofile
        eval "$(/usr/local/bin/brew shellenv)"
    fi
fi 

# Update Homebrew
echo "Updating Homebrew..."
brew update

echo "Installing Git using Homebrew..."

# Install Git using Homebrew
brew install git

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
