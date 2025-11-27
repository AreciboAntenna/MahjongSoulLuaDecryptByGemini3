import base64
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

# ==========================================
# Key extracted from memory dump
# ==========================================
# Hex: 77 72 65 6C 75 70 71 65 7A 64 66 72 71 64 73 64
KEY_STR = "wrelupqezdfrqdsd"

# Hex: 73 66 61 71 77 65 65 72 74 66 76 66 64 78 61 64
IV_STR  = "sfaqweertfvfdxad"

def decrypt_soul_lua(b64_data):
    try:
        # 1. Prepare the key
        key = KEY_STR.encode('utf-8')
        iv  = IV_STR.encode('utf-8')
        
        # 2. Base64 decoding
        encrypted_bytes = base64.b64decode(b64_data)
        
        # 3. AES decryption
        cipher = AES.new(key, AES.MODE_CBC, iv)
        decrypted = cipher.decrypt(encrypted_bytes)
        
        # 4. Remove padding
        # Soul uses PKCS7, but there may be some custom trailing 0 handling
        # Here we try standard padding first
        try:
            final_data = unpad(decrypted, AES.block_size)
        except:
            # Alternative solution: Manually remove trailing null characters
            final_data = decrypted.rstrip(b'\0')
            # Or remove based on the value of the last byte
            val = decrypted[-1]
            if 0 < val <= 16:
                final_data = decrypted[:-val]
        
        return final_data.decode('utf-8')
        
    except Exception as e:
        return f"Decryption failed: {e}"

if __name__ == "__main__":
    ## Test Params.lua
    test_data = "0WMUe/uM60pABxmaizlZhA=="
    print("Params.lua decryption result:", decrypt_soul_lua(test_data))

    ## Your Korean target file
    target_data = "H3pdf5rUmtjt/ihywkQL1OLEdOw75Uo/HqVmGAJgyCjcit+XAZbCw2S63AiTSRC9eYYF0WB9myXVpoxKR77A6ht9haImFuxaAnVOIWhxRFZZXBEPg5+/KtoMDLIcs2jWjpLzPkA/GOSushNqLBRTDi/GXi6VHSUGrd2f4L6nc5nVBQVIUKN0zakwaJmJyaAXYEY7PYZ75eRZ1TAvl+qSJoNyS6XwObQiEZhCzY/df4z4DxeYlY1t0TKkYJGwDfAgVuqI81XgufUlrGjVP8uDfTgsDJG6KVtNFrm68vHZ48/Dn4tWEU1vSjjGVuRaCTakOmbPPnXHwd+Rczb05ouHvF8Whuqzpj7oTSbwRIls1epRVGq6WHQuxKnjx5212nG/Qa+u65L2qQ6JweCqlLulJsdTldf7SmsGo9v+3yWqh6N1UztmDbVj1k/Rc36ZcwMmesrbTX8vOK7RTQw+Q8vjjmhAOdepx8BcyS1BjkuRmHbCstiT1U/q5CHtM0USPsmWOqgF2/bMWVXAz4BuBj11DSu4ruMWpius4D56c97JCOyrcIYeM7PxQV9BQrsSimuUSW2XsbUMx84jEFT5vr9SGg=="

    print("\n===== Target file decryption content =====")
    print(decrypt_soul_lua(target_data))