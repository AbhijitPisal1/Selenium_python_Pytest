import pytest

# --- Read TXT file ---
# List comprehension below reads each line, removes \n & spaces,
# and skips blank lines → same as clean readlines()
# Equivalent to:
#   lines = f.readlines()
#   lines = [line.strip() for line in lines if line.strip()]
with open('config.txt') as f:
    lines = [line.strip() for line in f if line.strip()]

# --- Convert key=value pairs into a dict ---
# Example file:
#   url = https://example.com
#   timeout = 30
data_dict = {}
for line in lines:
    key, value = line.split('=', 1)
    data_dict[key.strip()] = value.strip()

print("\nLoaded TXT key=value:", data_dict)

# --- Parametrize test ---
@pytest.mark.sanity
@pytest.mark.parametrize('config', [data_dict])
def test_txt_data(config):
    print(f"\nConfig loaded -> {config}")
    assert 'url' in config


"""
# --- Example for CSV-like TXT data ---
# If file looks like:
#   a,b,expected
#   1,2,3
#   4,5,9
# then use header/rows approach instead of key=value.

with open('data.txt') as f:
    lines = [line.strip() for line in f if line.strip()]
    header = lines[0].split(',')
    data = [dict(zip(header, line.split(','))) for line in lines[1:]]
    print("\nLoaded TXT CSV-like:", data)
"""

"""
# --- Using readlines() instead (longer way) ---
with open('config.txt') as f:
    lines = f.readlines()  # reads all lines at once
    lines = [line.strip() for line in lines if line.strip()]
"""
