"""
Generate Simple Test Audio Files (WAV format)
Creates 8 test tones - one for each song slot
"""

import wave
import struct
import math
import os

def generate_tone(filename, frequency, duration=3):
    """
    Generate a simple sine wave tone and save as WAV file
    
    Args:
        filename: Output filename (e.g., '1.wav')
        frequency: Frequency in Hz (e.g., 440 for A note)
        duration: Duration in seconds
    """
    sample_rate = 44100  # CD quality
    num_samples = int(sample_rate * duration)
    
    # Create wave file
    wav_file = wave.open(filename, 'w')
    wav_file.setnchannels(1)  # Mono
    wav_file.setsampwidth(2)  # 2 bytes per sample
    wav_file.setframerate(sample_rate)
    
    # Generate samples
    for i in range(num_samples):
        # Sine wave
        value = math.sin(2 * math.pi * frequency * i / sample_rate)
        
        # Apply fade in/out to avoid clicking
        if i < sample_rate * 0.1:  # Fade in first 0.1 seconds
            value *= (i / (sample_rate * 0.1))
        elif i > num_samples - sample_rate * 0.1:  # Fade out last 0.1 seconds
            value *= ((num_samples - i) / (sample_rate * 0.1))
        
        # Convert to 16-bit integer
        packed_value = struct.pack('<h', int(value * 32767 * 0.5))  # 50% volume
        wav_file.writeframes(packed_value)
    
    wav_file.close()
    print(f"✅ Created: {filename} ({frequency}Hz, {duration}s)")

# Main script
if __name__ == '__main__':
    print("\n🎵 Generating Test Audio Files...\n")
    
    # Different frequencies for variety (musical notes)
    frequencies = [
        261.63,  # C4 (Middle C) - Song 1
        293.66,  # D4 - Song 2
        329.63,  # E4 - Song 3
        349.23,  # F4 - Song 4
        392.00,  # G4 - Song 5
        440.00,  # A4 - Song 6
        493.88,  # B4 - Song 7
        523.25,  # C5 - Song 8
    ]
    
    # Generate 8 test files
    for i in range(1, 9):
        filename = f"{i}.wav"
        freq = frequencies[i-1]
        duration = 3 + i  # Different durations: 4s, 5s, 6s... 11s
        
        try:
            generate_tone(filename, freq, duration)
        except Exception as e:
            print(f"❌ Error creating {filename}: {e}")
    
    print("\n✅ All test audio files generated!")
    print("\nFiles created:")
    for i in range(1, 9):
        print(f"  ✓ {i}.wav")
    
    print("\n💡 Note: These are simple test tones.")
    print("   Replace with real MP3 files when ready!")
    print("   To use MP3s: Download songs → Rename to 1.mp3, 2.mp3, etc.\n")
