"""
Automated Image Downloader for Hope & Home Platform
Downloads free stock images and places them in the correct directory
"""

import os
import sys

try:
    import requests
except ImportError:
    print("Installing required package: requests")
    os.system("pip install requests")
    import requests

# Image URLs from Picsum (reliable, no rate limits)
IMAGE_SOURCES = {
    # Homepage images - Using Lorem Picsum with specific IDs
    'hero-children.jpg': 'https://picsum.photos/1920/1080?random=1',
    'donation-hands.jpg': 'https://picsum.photos/800/600?random=2',
    'verified-org.jpg': 'https://picsum.photos/800/600?random=3',
    'happy-family.jpg': 'https://picsum.photos/800/600?random=4',
    
    # Organization images
    'org-orphanage.jpg': 'https://picsum.photos/600/400?random=5',
    'org-trust.jpg': 'https://picsum.photos/600/400?random=6',
    'org-hospital.jpg': 'https://picsum.photos/600/400?random=7',
    
    # Children profile images
    'child-male-infant.jpg': 'https://picsum.photos/600/400?random=8',
    'child-female-infant.jpg': 'https://picsum.photos/600/400?random=9',
    'child-male-toddler.jpg': 'https://picsum.photos/600/400?random=10',
    'child-female-toddler.jpg': 'https://picsum.photos/600/400?random=11',
    'child-male-child.jpg': 'https://picsum.photos/600/400?random=12',
    'child-female-child.jpg': 'https://picsum.photos/600/400?random=13',
    
    # Donation page
    'donate-hero.jpg': 'https://picsum.photos/1920/600?random=14',
}

def download_image(url, filepath):
    """Download an image from URL and save to filepath"""
    try:
        print(f"Downloading {os.path.basename(filepath)}...", end=' ')
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        response = requests.get(url, timeout=30, headers=headers, allow_redirects=True)
        response.raise_for_status()
        
        # Verify we got image data
        content_type = response.headers.get('content-type', '')
        if 'image' not in content_type and len(response.content) < 1000:
            print(f"✗ Failed: Invalid image data")
            return False
        
        with open(filepath, 'wb') as f:
            f.write(response.content)
        
        # Verify file was created and has content
        if os.path.exists(filepath) and os.path.getsize(filepath) > 0:
            print("✓ Success")
            return True
        else:
            print("✗ Failed: File empty or not created")
            return False
            
    except Exception as e:
        print(f"✗ Failed: {str(e)[:50]}")
        return False

def create_images_directory():
    """Create the images directory if it doesn't exist"""
    images_dir = 'frontend/static/images'
    
    if not os.path.exists(images_dir):
        os.makedirs(images_dir)
        print(f"✓ Created directory: {images_dir}")
    else:
        print(f"✓ Directory exists: {images_dir}")
    
    return images_dir

def main():
    """Main function to download all images"""
    print("\n" + "="*60)
    print("  Hope & Home - Image Downloader")
    print("="*60)
    print("\nThis script will download free stock images for your website.")
    print("All images are from Unsplash (free to use).\n")
    
    # Check if we're in the right directory
    if not os.path.exists('frontend'):
        print("✗ Error: Please run this script from the project root directory")
        print("  (The directory containing 'frontend' and 'backend' folders)")
        sys.exit(1)
    
    # Create images directory
    images_dir = create_images_directory()
    
    print(f"\n📥 Downloading {len(IMAGE_SOURCES)} images...\n")
    
    # Download all images
    success_count = 0
    failed_count = 0
    
    for filename, url in IMAGE_SOURCES.items():
        filepath = os.path.join(images_dir, filename)
        
        # Skip if file already exists
        if os.path.exists(filepath):
            print(f"Skipping {filename} (already exists)")
            success_count += 1
            continue
        
        if download_image(url, filepath):
            success_count += 1
        else:
            failed_count += 1
    
    # Print summary
    print("\n" + "="*60)
    print("  Download Complete!")
    print("="*60)
    print(f"\n✓ Successfully downloaded: {success_count}/{len(IMAGE_SOURCES)}")
    
    if failed_count > 0:
        print(f"✗ Failed downloads: {failed_count}")
        print("\nYou can manually download failed images from:")
        print("https://unsplash.com")
    
    print(f"\n📁 Images saved to: {images_dir}")
    print("\n🚀 Next steps:")
    print("   1. Run your application: python backend/app.py")
    print("   2. Open browser: http://localhost:5000")
    print("   3. Enjoy your beautiful website with images!\n")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
