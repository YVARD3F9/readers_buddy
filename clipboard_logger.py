import pyperclip
import time
import os

# --- Configuration ---
# Your specific file path using a raw string (r"...") to handle backslashes correctly.
OUTPUT_FILE = r"C:\assignment\word_meaning.txt"
# How often (in seconds) the script checks the clipboard. 
CHECK_INTERVAL = 0.5 
# ---------------------

def log_clipboard():
    """Monitors the clipboard and logs new, unique text to the dedicated file."""
    print("📋 Starting clipboard monitor...")
    print(f"Notes will be saved to: {OUTPUT_FILE}")
    print("Press Ctrl+C to stop the script if running in console.")

    # Initialize the last known clipboard content
    last_content = ""
    try:
        # Attempt to get initial content, strip leading/trailing whitespace
        last_content = pyperclip.paste().strip()
    except pyperclip.PyperclipException:
        print("Warning: Could not access clipboard initially. Proceeding...")

    try:
        while True:
            # Get the current clipboard content
            try:
                current_content = pyperclip.paste().strip()
            except pyperclip.PyperclipException:
                # Handle cases where the clipboard is empty or has non-text data
                current_content = ""
            
            # Check if the content is new and not empty
            if current_content and current_content != last_content:
                
                # Simple check to skip likely file paths, you can remove this block if needed
                if current_content.startswith(('C:\\', '/Users/', '/home/', 'https://', 'http://')):
                     print(f"Skipping potential path/URL: {current_content[:50]}...")
                     last_content = current_content # Still update to avoid re-logging it
                     time.sleep(CHECK_INTERVAL)
                     continue

                # Prepare the entry with a timestamp separator
                # timestamp = time.strftime("[%Y-%m-%d %H:%M:%S]")
                # The '\n---\n' creates a visual separator in the text file
                log_entry = f"\n---\n{current_content}"
                
                # Append the new content to the dedicated file
                # 'a' means append, 'encoding="utf-8"' ensures special characters are saved
                with open(OUTPUT_FILE, "a", encoding="utf-8") as f:
                    f.write(log_entry)
                
                # Print a confirmation (only visible if running with .py, not .pyw)
                print(f"✅ Copied and saved new entry (Length: {len(current_content)} chars).")
                
                # Update the last known content
                last_content = current_content

            # Wait for the next check
            time.sleep(CHECK_INTERVAL)

    except KeyboardInterrupt:
        print("\n👋 Clipboard monitor stopped by user.")
    except Exception as e:
        print(f"\n❌ An unexpected error occurred: {e}")

if __name__ == "__main__":
    log_clipboard()