"""
Image Verification Script
Checks if all required images exist and are valid
"""

import os
import sys

def check_images():
    """Check if all required images exist"""
    
    images_dir = 'frontend/static/images'
    
    required_images = [
        'hero-children.jpg',
        'donation-hands.jpg',
        'verified-org.jpg',
        'happy-family.jpg',
        'org-orphanage.jpg',
        'org-trust.jpg',
        'org-hospital.jpg',
        'child-male-infant.jpg',
        'child-female-infant.jpg',
        'child-male-toddler.jpg',
        'child-female-toddler.jpg',
        'child-male-child.jpg',
        'child-female-child.jpg',
        'donate-hero.jpg',
    ]
    
    print("\n" + "="*60)
    print("  Image Verification")
    print("="*60)
    
    if not os.path.exists(images_dir):
        print(f"\n✗ Images directory not found: {images_dir}")
        print("  Run: python download_images.py")
        return False
    
    print(f"\n📁 Checking images in: {images_dir}\n")
    
    found = 0
    missing = 0
    
    for image in required_images:
        filepath = os.path.join(images_dir, image)
        
        if os.path.exists(filepath):
            size = os.path.getsize(filepath)
            if size > 0:
                print(f"✓ {image:30} ({size:,} bytes)")
                found += 1
            else:
                print(f"✗ {image:30} (empty file)")
                missing += 1
        else:
            print(f"✗ {image:30} (missing)")
            missing += 1
    
    print("\n" + "="*60)
    print(f"  Found: {found}/{len(required_images)}")
    if missing > 0:
        print(f"  Missing: {missing}")
    print("="*60)
    
    if missing > 0:
        print("\n💡 To download missing images:")
        print("   python download_images.py\n")
        return False
    else:
        print("\n✓ All images are present!\n")
        return True

if __name__ == "__main__":
    check_images()
