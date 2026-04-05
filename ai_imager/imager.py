from . import logging, getExc, error_handler
from io import BytesIO
from PIL import Image
import requests
from math import ceil
from concurrent.futures import ThreadPoolExecutor, as_completed

CASPER_API_BASE = "https://apis.xcasper.space/api"


class openai_handler:
    def __init__(self, args: object):
        pass

    def _fetch_deepai_image(self, prompt: str) -> str | None:
        """Fetch one image URL from DeepAI endpoint."""
        try:
            resp = requests.get(
                f"{CASPER_API_BASE}/ai/deepai",
                params={"prompt": prompt},
                timeout=60,
            )
            data = resp.json()
            if data.get("success") and data.get("image_url"):
                return data["image_url"]
            logging.warning(f"DeepAI failed: {data.get('error', 'unknown error')}")
            return None
        except Exception as e:
            logging.error(f"DeepAI request error: {e}")
            return None

    def _fetch_magicstudio_image(self, prompt: str) -> str | None:
        """Fetch one image URL from Magic Studio endpoint."""
        try:
            resp = requests.get(
                f"{CASPER_API_BASE}/ai/magicstudio",
                params={"prompt": prompt},
                timeout=60,
            )
            data = resp.json()
            if data.get("success") and data.get("image_url"):
                return data["image_url"]
            logging.warning(f"MagicStudio failed: {data.get('error', 'unknown error')}")
            return None
        except Exception as e:
            logging.error(f"MagicStudio request error: {e}")
            return None

    @error_handler()
    def create_from_prompt(
        self, prompt: str, total_images: int = 2, image_size: str = "512x512"
    ):
        """Create images from a text prompt using xcasper.space DeepAI endpoint.

        Args:
            prompt (str): Description of the desired image
            total_images (int, optional): Number of images to generate. Defaults to 2.
            image_size (str, optional): Image size (ignored, xcasper returns fixed size).

        Returns:
            list|str: List of image URLs or error message
        """
        total_images = int(total_images)
        urls = []
        with ThreadPoolExecutor(max_workers=min(total_images, 4)) as executor:
            futures = [executor.submit(self._fetch_deepai_image, prompt) for _ in range(total_images)]
            for future in as_completed(futures):
                result = future.result()
                if result:
                    urls.append(result)
        if not urls:
            return "Failed to generate images. Please try again."
        return urls

    @error_handler()
    def create_edit(
        self,
        original_image_path: str,
        masked_image_path: str,
        prompt: str,
        total_images: int = 1,
        image_size: str = "512x512",
        path_to_image=None,
    ) -> list:
        """Generate new images based on a text prompt (mask/edit via xcasper DeepAI).

        Note: xcasper.space doesn't support true inpainting, so this generates
        new images matching the prompt instead.
        """
        total_images = int(total_images)
        urls = []
        with ThreadPoolExecutor(max_workers=min(total_images, 4)) as executor:
            futures = [executor.submit(self._fetch_deepai_image, prompt) for _ in range(total_images)]
            for future in as_completed(futures):
                result = future.result()
                if result:
                    urls.append(result)
        if not urls:
            return "Failed to generate images. Please try again."
        return urls

    @error_handler()
    def create_variation(
        self, path_to_image: str, total_images: int = 1, image_size: str = "512x512"
    ) -> list:
        """Generate image variations using xcasper.space Magic Studio endpoint.

        Note: xcasper.space doesn't support true image variations, so this generates
        new images using a generic creative prompt instead.
        """
        total_images = int(total_images)
        prompt = "a creative artistic variation, high quality, detailed"
        urls = []
        with ThreadPoolExecutor(max_workers=min(total_images, 4)) as executor:
            futures = [executor.submit(self._fetch_magicstudio_image, prompt) for _ in range(total_images)]
            for future in as_completed(futures):
                result = future.result()
                if result:
                    urls.append(result)
        if not urls:
            with ThreadPoolExecutor(max_workers=min(total_images, 4)) as executor:
                futures = [executor.submit(self._fetch_deepai_image, prompt) for _ in range(total_images)]
                for future in as_completed(futures):
                    result = future.result()
                    if result:
                        urls.append(result)
        if not urls:
            return "Failed to generate images. Please try again."
        return urls

    @error_handler()
    def create_with_bing(
        self, prompt: str, total_images: int = 2, image_size: str = None
    ) -> list:
        """Generate images using xcasper.space Magic Studio endpoint."""
        total_images = int(total_images)
        urls = []
        with ThreadPoolExecutor(max_workers=min(total_images, 4)) as executor:
            futures = [executor.submit(self._fetch_magicstudio_image, prompt) for _ in range(total_images)]
            for future in as_completed(futures):
                result = future.result()
                if result:
                    urls.append(result)
        if not urls:
            with ThreadPoolExecutor(max_workers=min(total_images, 4)) as executor:
                futures = [executor.submit(self._fetch_deepai_image, prompt) for _ in range(total_images)]
                for future in as_completed(futures):
                    result = future.result()
                    if result:
                        urls.append(result)
        if not urls:
            return "Failed to generate images. Please try again."
        return urls

    def _get_image_bytes(
        self, path_to_image: str, image_resolution: int = 512, no_mods: bool = False
    ) -> bytes:
        if no_mods:
            return open(path_to_image, "r+b")
        image = Image.open(path_to_image)
        image = image.resize((image_resolution, image_resolution))
        image = image.convert("RGBA")
        byte_stream = BytesIO()
        image.save(byte_stream, format="PNG")
        return byte_stream.getvalue()
