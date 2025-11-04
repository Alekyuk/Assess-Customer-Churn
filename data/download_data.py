import requests
from pathlib import Path

# Create data directory if it doesn't exist
data_dir = Path('data')
data_dir.mkdir(exist_ok=True)

# URLs for the datasets (these are direct download links from Kaggle)
urls = {
    'telecom_demographics.csv': 'https://storage.googleapis.com/kagglesdsdata/datasets/5778614/9496274/telecom_demographics.csv?X-Goog-Algorithm=GOOG4-RSA-SHA256&X-Goog-Credential=gcp-kaggle-com%40kaggle-161607.iam.gserviceaccount.com%2F20251104%2Fauto%2Fstorage%2Fgoog4_request&X-Goog-Date=20251104T140240Z&X-Goog-Expires=259200&X-Goog-SignedHeaders=host&X-Goog-Signature=82e36f7cf808363301075353ab1f02c499cc124dd014fc8279c67df9cbb71f0fbc210882f16ccdaba64a348f715b868fd2d71b4a68ef23b5c4058c21d5348bc21ced179d2e73aaf54edf4417e043b702220719dc064d4873ef2858a6aa097d5f2c9298723b79d5566dd866a320dd5c14c2ebfc625a298685a52057840da106ac32789537398c0c95ea3e1458409d43662c3274998083f9f5654851bb180e22ba048fc5c49ee706687c6304be0106bb15864bae48b2ce9bf45b07ba4f523760e2761e764f807d727f626c343cedc5185e97750c45e25db8c04551d8317f1f126f0079221512607f662b225806a0a7a88bf8087c405bab0666f9d97dcda0739b87',
    'telecom_usage.csv': 'https://storage.googleapis.com/kagglesdsdata/datasets/5778614/9496274/telecom_usage.csv?X-Goog-Algorithm=GOOG4-RSA-SHA256&X-Goog-Credential=gcp-kaggle-com%40kaggle-161607.iam.gserviceaccount.com%2F20251104%2Fauto%2Fstorage%2Fgoog4_request&X-Goog-Date=20251104T140327Z&X-Goog-Expires=259200&X-Goog-SignedHeaders=host&X-Goog-Signature=0e18462bc202bbaca7137af4b545d8de4c831c408f0bfb271bea30f245568d593b5589124160d9ed639d71a6d00bebc14e547ad9dcc0a78de5b1b5303a3db3db35a36882c52a27ee0b075341f3c96d1b462ca292f83fcf62f38c81580b42fa5a1c9a10d0d03c1d147947f6359f1c536846ff627da3fe43543a66a964432cfda5f7b6702212eac2ffd5b2cc259fd473fab6dca4a3fc29807856457f8e0640f25d63e821bcc226921b81422a2121b46adc6841ef626dfb5c6f691cc99d60846b36a3f11a570a03232791d1f473d5a98db5e3c69c08ee167c45a35367f2380d17d6facc133da011ff3dca1670d5fe03b279963c39acd75f7b27d2294858a7c307a2'
}

# Download each file
for filename, url in urls.items():
    filepath = data_dir / filename
    print(f"Downloading {filename}...")
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        with open(filepath, 'wb') as f:
            f.write(response.content)
        print(f"Successfully downloaded {filename}")
    except requests.RequestException as e:
        print(f"Failed to download {filename}: {e}")

print("Data download complete.")