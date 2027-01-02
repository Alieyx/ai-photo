import time
import requests
from urllib.parse import quote

class ImgAPI:
    def download_image(self, prompt):
        urls = [
            f"https://image.pollinations.ai/image/{quote(prompt)}?nologo=true",
            f"https://gen.pollinations.ai/image/{quote(prompt)}",
        ]

        for url in urls:
            for _ in range(2):
                r = requests.get(url, timeout=30)
                if r.status_code == 200 and "image" in r.headers.get("Content-Type", ""):
                    with open("generated_image.jpg", "wb") as f:
                        f.write(r.content)
                    return "generated_image.jpg"
                time.sleep(1)

        raise RuntimeError(f"Resim gelmedi ({r.status_code})")

api = ImgAPI()
