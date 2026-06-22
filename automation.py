import os
import shutil
import re
import requests
import time
 
 

# TASK A: Move .jpg files to a new folder

def move_jpg_files(source_folder="sample_images", dest_folder="moved_images"):
    """
    Moves all .jpg files from source_folder to dest_folder.
    Creates the destination folder if it doesn't exist.
    """
    print("\n📁 TASK A: Move .jpg Files")
    print("-" * 40)
 
    # Create folders for demo if they don't exist
    os.makedirs(source_folder, exist_ok=True)
    os.makedirs(dest_folder, exist_ok=True)
 
    # Create some dummy .jpg files for demonstration
    demo_files = ["photo1.jpg", "photo2.jpg", "photo3.jpg", "notes.txt", "data.csv"]
    for fname in demo_files:
        open(os.path.join(source_folder, fname), "w").close()
 
    # Move only .jpg files
    moved = 0
    for filename in os.listdir(source_folder):
        if filename.lower().endswith(".jpg"):
            src = os.path.join(source_folder, filename)
            dst = os.path.join(dest_folder, filename)
            shutil.move(src, dst)
            print(f"  ✅ Moved: {filename}")
            moved += 1
 
    if moved == 0:
        print("  ⚠️  No .jpg files found in source folder.")
    else:
        print(f"\n  📦 Total files moved: {moved}")
        print(f"  📂 Destination: '{dest_folder}/'")
 
 
# TASK B: Extract emails from a .txt file
def extract_emails(input_file="sample_emails.txt", output_file="extracted_emails.txt"):
    """
    Reads input_file, finds all email addresses using regex,
    and saves unique emails to output_file.
    """
    print("\n📧 TASK B: Extract Email Addresses")
    print("-" * 40)
 
    # Create a sample text file for demonstration
    sample_text = """
    Hello, please contact us at support@codealpha.tech for assistance.
    You can also reach our team at services@codealpha.tech.
    For billing issues, email billing@company.com or admin@mysite.org.
    Invalid entries like @noemail or missingat.com will be ignored.
    Duplicate: support@codealpha.tech should appear only once.
    Intern queries: intern.raza@uos.edu.pk
    """
    with open(input_file, "w") as f:
        f.write(sample_text)
    print(f"  📄 Sample file created: '{input_file}'")
 
    # Read the file
    with open(input_file, "r") as f:
        content = f.read()
 
    # Regex pattern for emails
    email_pattern = r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}"
    emails = re.findall(email_pattern, content)
 
    # Remove duplicates while preserving order
    unique_emails = list(dict.fromkeys(emails))
 
    if not unique_emails:
        print("  ⚠️  No email addresses found.")
        return
 
    # Save to output file
    with open(output_file, "w") as f:
        f.write("Extracted Email Addresses\n")
        f.write("=" * 30 + "\n")
        for email in unique_emails:
            f.write(email + "\n")
 
    print(f"  ✅ Found {len(unique_emails)} unique email(s):")
    for email in unique_emails:
        print(f"     • {email}")
    print(f"\n  💾 Saved to: '{output_file}'")
 
 

# TASK C: Scrape webpage title and save it

def scrape_webpage_title(url="https://raw.githubusercontent.com/public-apis/public-apis/master/README.md", output_file="scraped_title.txt"):
    """
    Fetches the given URL and extracts the page <title>.
    Saves the title and URL to output_file.
    Default URL: httpbin.org/html — a public test page that always works.
    You can change the URL to any website you like.
    """
    print("\n🌐 TASK C: Scrape Webpage Title")
    print("-" * 40)
 
    try:
        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0.0.0 Safari/537.36"
            )
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
 
        # Extract title using regex (no external library needed)
        match = re.search(r"<title[^>]*>(.*?)</title>", response.text, re.IGNORECASE | re.DOTALL)
        if match:
            title = match.group(1).strip()
        else:
            # Fallback 1: first <h1> tag (HTML pages)
            h1_match = re.search(r"<h1[^>]*>(.*?)</h1>", response.text, re.IGNORECASE | re.DOTALL)
            if h1_match:
                title = h1_match.group(1).strip()
            else:
                # Fallback 2: first Markdown heading (# Heading) for raw .md files
                md_match = re.search(r"^#\s+(.+)", response.text, re.MULTILINE)
                title = md_match.group(1).strip() if md_match else "No title found"
 
        print(f"  🔗 URL   : {url}")
        print(f"  📰 Title : {title}")
 
        # Save result
        with open(output_file, "w") as f:
            f.write(f"URL   : {url}\n")
            f.write(f"Title : {title}\n")
            f.write(f"Scraped at: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
 
        print(f"\n  💾 Saved to: '{output_file}'")
 
    except requests.exceptions.ConnectionError:
        print("  ⚠️  Could not connect. Check your internet connection.")
    except requests.exceptions.Timeout:
        print("  ⚠️  Request timed out.")
    except requests.exceptions.RequestException as e:
        print(f"  ⚠️  Error: {e}")
 
 

# MAIN — Run all automation tasks

def main():
    print("=" * 50)
    print("  🤖 TASK AUTOMATION SCRIPT — CodeAlpha")
    print("=" * 50)
    print("Running 3 automation tasks...\n")
 
    move_jpg_files()
    extract_emails()
    scrape_webpage_title()
 
    print("\n" + "=" * 50)
    print("  ✅ All automation tasks completed!")
    print("=" * 50)
 
 
if __name__ == "__main__":
    main()