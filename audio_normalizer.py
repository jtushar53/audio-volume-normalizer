#!/usr/bin/env python3
"""
Audio Volume Normalizer
A beginner-friendly Python script that demonstrates audio processing concepts:
- Generates a chirp sound (frequency sweep)
- Adds realistic volume variations
- Normalizes audio to prevent clipping
- Provides before/after comparisons
"""

import numpy as np
import soundfile as sf
import os
import matplotlib.pyplot as plt
from pathlib import Path

def create_output_directory():
    """Create output directory if it doesn't exist"""
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)
    return output_dir

def generate_chirp_sound(duration=2.0, sample_rate=44100, start_freq=200, end_freq=800):
    """
    Generate a chirp sound that sweeps from start_freq to end_freq Hz
    
    Args:
        duration: Length of the sound in seconds
        sample_rate: Number of samples per second
        start_freq: Starting frequency in Hz
        end_freq: Ending frequency in Hz
    
    Returns:
        numpy array containing the audio signal
    """
    print(f"Generating {duration}s chirp from {start_freq}Hz to {end_freq}Hz...")
    
    # Create time array
    t = np.linspace(0, duration, int(sample_rate * duration), False)
    
    # Generate linear frequency sweep (chirp)
    # Frequency changes linearly over time
    freq_sweep = start_freq + (end_freq - start_freq) * t / duration
    
    # Create the chirp signal using the instantaneous frequency
    # Phase is the integral of frequency over time
    phase = 2 * np.pi * (start_freq * t + 0.5 * (end_freq - start_freq) * t**2 / duration)
    chirp = np.sin(phase)
    
    return chirp, sample_rate

def add_volume_variation(audio_signal, variation_strength=0.3):
    """
    Add realistic volume variations to simulate real-world audio
    
    Args:
        audio_signal: Input audio as numpy array
        variation_strength: How much volume variation to add (0.0 to 1.0)
    
    Returns:
        Modified audio signal with volume variations
    """
    print(f"Adding volume variation (strength: {variation_strength})...")
    
    # Create smooth random volume envelope
    envelope_length = len(audio_signal) // 100  # Control points every 1% of signal
    random_envelope = np.random.uniform(0.5, 1.5, envelope_length)
    
    # Interpolate to match signal length for smooth transitions
    envelope_smooth = np.interp(
        np.linspace(0, envelope_length-1, len(audio_signal)),
        np.arange(envelope_length),
        random_envelope
    )
    
    # Apply volume envelope with some base level
    base_level = 1.0 - variation_strength
    volume_envelope = base_level + variation_strength * envelope_smooth
    
    # Apply volume variations
    varied_audio = audio_signal * volume_envelope
    
    return varied_audio

def measure_audio_levels(audio_signal, label="Audio"):
    """
    Measure and display audio level statistics
    
    Args:
        audio_signal: Audio signal as numpy array
        label: Description for the measurements
    
    Returns:
        Dictionary with level measurements
    """
    # Calculate various level measurements
    peak_level = np.max(np.abs(audio_signal))
    rms_level = np.sqrt(np.mean(audio_signal**2))
    
    # Convert to dB (decibels)
    peak_db = 20 * np.log10(peak_level) if peak_level > 0 else -np.inf
    rms_db = 20 * np.log10(rms_level) if rms_level > 0 else -np.inf
    
    measurements = {
        'peak_linear': peak_level,
        'rms_linear': rms_level,
        'peak_db': peak_db,
        'rms_db': rms_db
    }
    
    print(f"\n{label} Level Measurements:")
    print(f"  Peak Level: {peak_level:.4f} ({peak_db:.2f} dB)")
    print(f"  RMS Level:  {rms_level:.4f} ({rms_db:.2f} dB)")
    
    return measurements

def normalize_audio(audio_signal, target_level=0.95):
    """
    Normalize audio to prevent clipping while maintaining dynamics
    
    Args:
        audio_signal: Input audio signal
        target_level: Target peak level (0.0 to 1.0, where 1.0 = maximum)
    
    Returns:
        Normalized audio signal
    """
    print(f"Normalizing audio to {target_level:.2f} peak level...")
    
    # Find the current peak level
    current_peak = np.max(np.abs(audio_signal))
    
    if current_peak == 0:
        print("Warning: Audio signal is silent!")
        return audio_signal
    
    # Calculate scaling factor
    scale_factor = target_level / current_peak
    
    # Apply normalization
    normalized = audio_signal * scale_factor
    
    print(f"Applied scale factor: {scale_factor:.4f}")
    
    return normalized

def save_audio_file(audio_signal, filename, sample_rate=44100):
    """
    Save audio signal to a WAV file
    
    Args:
        audio_signal: Audio data as numpy array
        filename: Output filename
        sample_rate: Sample rate in Hz
    """
    print(f"Saving audio to: {filename}")
    sf.write(filename, audio_signal, sample_rate)

def create_comparison_plot(original_audio, normalized_audio, sample_rate, output_dir):
    """
    Create a visual comparison plot of original vs normalized audio
    
    Args:
        original_audio: Original audio signal
        normalized_audio: Normalized audio signal
        sample_rate: Sample rate for time axis
        output_dir: Directory to save the plot
    """
    print("Creating comparison visualization...")
    
    # Create time axis
    duration = len(original_audio) / sample_rate
    time = np.linspace(0, duration, len(original_audio))
    
    # Create subplot figure
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
    
    # Plot original audio
    ax1.plot(time, original_audio, 'b-', linewidth=0.5, alpha=0.7)
    ax1.set_title('Original Audio with Volume Variations')
    ax1.set_ylabel('Amplitude')
    ax1.grid(True, alpha=0.3)
    ax1.set_ylim(-1.1, 1.1)
    
    # Plot normalized audio
    ax2.plot(time, normalized_audio, 'r-', linewidth=0.5, alpha=0.7)
    ax2.set_title('Normalized Audio (Clipping Prevention)')
    ax2.set_xlabel('Time (seconds)')
    ax2.set_ylabel('Amplitude')
    ax2.grid(True, alpha=0.3)
    ax2.set_ylim(-1.1, 1.1)
    
    plt.tight_layout()
    
    # Save the plot
    plot_filename = output_dir / "audio_comparison.png"
    plt.savefig(plot_filename, dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"Comparison plot saved to: {plot_filename}")

def main():
    """
    Main function that orchestrates the entire audio processing workflow
    """
    print("=== Audio Volume Normalizer ===")
    print("This script demonstrates audio processing concepts with a practical example.\n")
    
    # Create output directory
    output_dir = create_output_directory()
    
    # Step 1: Generate chirp sound
    print("Step 1: Generating chirp sound...")
    original_chirp, sample_rate = generate_chirp_sound(
        duration=2.0,
        sample_rate=44100,
        start_freq=200,
        end_freq=800
    )
    
    # Step 2: Add realistic volume variations
    print("\nStep 2: Adding volume variations...")
    varied_audio = add_volume_variation(original_chirp, variation_strength=0.4)
    
    # Step 3: Measure original audio levels
    print("\nStep 3: Analyzing original audio...")
    original_measurements = measure_audio_levels(varied_audio, "Original Audio")
    
    # Step 4: Normalize the audio
    print("\nStep 4: Normalizing audio...")
    normalized_audio = normalize_audio(varied_audio, target_level=0.95)
    
    # Step 5: Measure normalized audio levels
    print("\nStep 5: Analyzing normalized audio...")
    normalized_measurements = measure_audio_levels(normalized_audio, "Normalized Audio")
    
    # Step 6: Save both versions
    print("\nStep 6: Saving audio files...")
    original_filename = output_dir / "original_with_variations.wav"
    normalized_filename = output_dir / "normalized_audio.wav"
    
    save_audio_file(varied_audio, original_filename, sample_rate)
    save_audio_file(normalized_audio, normalized_filename, sample_rate)
    
    # Step 7: Create comparison visualization
    print("\nStep 7: Creating visualization...")
    create_comparison_plot(varied_audio, normalized_audio, sample_rate, output_dir)
    
    # Step 8: Summary
    print("\n" + "="*50)
    print("PROCESSING COMPLETE!")
    print("="*50)
    
    print(f"\nFiles created in '{output_dir}' directory:")
    print(f"  • original_with_variations.wav - Audio with volume variations")
    print(f"  • normalized_audio.wav - Processed audio (clipping prevented)")
    print(f"  • audio_comparison.png - Visual comparison chart")
    
    print(f"\nBefore/After Comparison:")
    print(f"  Original Peak:    {original_measurements['peak_linear']:.4f}")
    print(f"  Normalized Peak:  {normalized_measurements['peak_linear']:.4f}")
    print(f"  Improvement:      {normalized_measurements['peak_db'] - original_measurements['peak_db']:.2f} dB")
    
    print(f"\nKey Learning Points:")
    print(f"  ✓ Generated chirp sound (frequency sweep from 200-800 Hz)")
    print(f"  ✓ Added realistic volume variations to simulate real audio")
    print(f"  ✓ Prevented clipping through normalization")
    print(f"  ✓ Maintained relative dynamics between loud and quiet parts")
    print(f"  ✓ Saved both versions for comparison")
    
    print(f"\nTo hear the difference:")
    print(f"  1. Play both WAV files in your audio player")
    print(f"  2. Notice how the normalized version is more consistent")
    print(f"  3. Check the visualization to see the waveform differences")

if __name__ == "__main__":
    main()