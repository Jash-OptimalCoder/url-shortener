import random
import string
import re

def generate_short_code(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

def is_valid_url(url):
    regex = re.compile(
        r'^(https?://)'
        r'((([A-Za-z0-9-]+\.)+[A-Za-z]{2,})|localhost)'
        r'(:\d+)?(/.*)?$'
    )
    return re.match(regex, url) is not None
 
