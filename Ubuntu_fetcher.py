import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image():
    # Intro message
    print("🌍 Welcome to the Ubuntu Image Fetcher")
    print("A mindful tool for connecting, sharing, and storing images from the web.\n")

    # Prompt user for an image URL
    url = input("Please enter the image URL: ").strip()

    # Directory to save images
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        # Fetch the image
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        # Extract filename or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename or "." not in filename:
            filename = f"image_{uuid.uuid4().hex}.jpg"

        filepath = os.path.join(save_dir, filename)

        # Save image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"\n✅ Successfully fetched: {filename}")
        print(f"✅ Image saved to {filepath}")

        # Closing message
        print("\n🤝 Connection built. Knowledge shared. Community strengthened.")

    except requests.exceptions.MissingSchema:
        print("\n❌ Invalid URL. Remember to start with http:// or https://")
    except requests.exceptions.ConnectionError:
        print("\n❌ Could not connect. Please check your internet connection.")
    except requests.exceptions.Timeout:
        print("\n❌ Request timed out. Try again later.")
    except requests.exceptions.HTTPError as http_err:
        print(f"\n❌ HTTP error occurred: {http_err}")
    except Exception as e:
        print(f"\n❌ An unexpected error occurred: {e}")


if __name__ == "__main__":
    fetch_image()
