"""
- Description: time based augmentation techniques/manipulations for audio data.
"""
import os
import math
import random
import warnings
import subprocess
import numpy as np
from .utils.io import read_file, write_file


def eliminate_silence(infile):
    """
    Eliminate silence from voice file using ffmpeg library.

    Args:
        infile  (str) : Path to get the original voice file from.

    Returns:
        list including True for successful authentication, False otherwise and
        a percentage value representing the certainty of the decision.
    """
    pass


def random_cropping(infile, min_len=1):
    """
    Crop the infile with an input minimum duration.

    Args:
        infile    (str) : Input filename.
        min_len (float) : Minimum duration for randomly cropped excerpt
    """
    pass


def slow_down(input_file, coefficient=0.8):
    """
    Slow or stretch a wave.

    Args:
        infile        (str) : Input filename.
        coefficient (float) : coefficient caracterising the slowing degree.
    """
    pass


def speed(input_file, coefficient=1.25):
    """
    Speed or shrink a wave.

    Args:
        infile        (str) : Input filename.
        coefficient (float) : coefficient caracterising the speeding degree.
    """
    pass


def shift_time(infile, tshift, direction):
    """
    Augment audio data by shifting the time in the file. Signal can be shifted
    to the left or right.

    Note:
        Time shifting is simply moving the audio to left/right with a random second.
        If shifting audio to left (fast forward) with x seconds, first x seconds will mark as 0 (i.e. silence).
        If shifting audio to right (back forward) with x seconds, last x seconds will mark as 0 (i.e. silence).

    Args:
        infile    (str) : Input filename.
        tshift    (int) : Signal time shift in seconds.
        direction (str) : shift direction (to the left or right).
    """
    pass


def reverse(infile):
    """
    Inverses the input signal to play from the end to the beginning and writes it
    to an output file

    Args:
        infile (str): Input filename.
    """
    pass



def resample_audio(infile, sr):
    """
    Resample the signal according a new input sampling rate with respect to the
    Nyquist-Shannon theorem.

    Args:
        infile (str) : input filename/path.
        sr     (int) : new sampling rate.
    """
    pass
