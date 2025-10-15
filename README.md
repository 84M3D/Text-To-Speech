# Persian/English Text-to-Speech Telegram Bot

This project is a Telegram bot that converts text messages to speech using the `edge-tts` library. It supports both Persian and English text, automatically selecting an appropriate voice based on the input language.

## Features
- Converts text to speech in Persian or English .
- Automatically detects Persian text by checking for Persian characters.
- Saves the generated audio temporarily and sends it as a voice message in Telegram.
- Cleans up temporary files after sending the voice message.

## Prerequisites
- Python 3.8+
- A Telegram bot token (obtained from [BotFather](https://t.me/BotFather))
- Required Python packages (listed in `requirements.txt`)

## Installation
1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-directory>
   ```
2. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Create a `.env` file in the project root and add your Telegram bot token:
   ```plaintext
   API_TOKEN=your-telegram-bot-token
   ```
5. Run the bot:
   ```bash
   python main.py
   ```

## Usage
1. Start the bot on Telegram by sending `/start` or `/help`.
2. Send any text message (Persian or English).
3. The bot will respond with a voice message of the text read aloud.

## Project Structure
- `main.py`: The main script containing the bot logic.
- `requirements.txt`: Lists all required Python packages.
- `.env`: Stores the Telegram bot token (not included in version control).
- `voices/`: Temporary directory for storing generated audio files.

## Dependencies
See `requirements.txt` for a complete list of dependencies.

## Notes
- The bot creates a `voices` directory to store temporary audio files, which are deleted after sending.
- If an error occurs during text-to-speech conversion, the bot will reply with an error message in Persian.
- Ensure the `.env` file is correctly configured with your Telegram bot token.

## Contributing
Feel free to submit issues or pull requests to improve the project.

## License
This project is licensed under the MIT License.