
import cv2
import numpy as np


def resize_with_padding(frame, target_size=(160, 120)):
    """
    Resize a frame while preserving its aspect ratio.
    Empty areas are filled with black padding.
    """

    if frame is None or frame.ndim != 3 or frame.shape[2] != 3:
        raise ValueError("Expected a valid three-channel video frame")

    target_width, target_height = target_size
    original_height, original_width = frame.shape[:2]

    if target_width <= 0 or target_height <= 0:
        raise ValueError("Target dimensions must be positive")

    scale = min(
        target_width / original_width,
        target_height / original_height
    )

    new_width = round(original_width * scale)
    new_height = round(original_height * scale)

    interpolation = (
        cv2.INTER_AREA if scale < 1 else cv2.INTER_LINEAR
    )

    resized = cv2.resize(
        frame,
        (new_width, new_height),
        interpolation=interpolation
    )

    canvas = np.zeros(
        (target_height, target_width, 3),
        dtype=np.uint8
    )

    x_offset = (target_width - new_width) // 2
    y_offset = (target_height - new_height) // 2

    canvas[
        y_offset:y_offset + new_height,
        x_offset:x_offset + new_width
    ] = resized

    return canvas


def preprocess_frame(frame, target_size=(160, 120)):
    """
    Resize the frame and scale pixel values to [0, 1].
    """

    resized = resize_with_padding(frame, target_size)

    normalized = resized.astype(np.float32) / 255.0

    return normalized


def read_preprocessed_frame(
    video_path,
    frame_index=0,
    target_size=(160, 120)
):
    """
    Read one video frame and return its preprocessed version.
    """

    if frame_index < 0:
        raise ValueError("Frame index cannot be negative")

    cap = cv2.VideoCapture(str(video_path))

    if not cap.isOpened():
        raise ValueError(f"Cannot open video: {video_path}")

    try:
        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_index)
        success, frame = cap.read()

        if not success:
            raise ValueError(
                f"Cannot read frame {frame_index}: {video_path}"
            )

        return preprocess_frame(frame, target_size)

    finally:
        cap.release()
