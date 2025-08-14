import utils.session
from collections import Counter
import statistics
import math
import random
import psycopg2


data = {
    "MONDAY": ["GREEN", "YELLOW", "GREEN", "BROWN", "BLUE", "PINK", "BLUE", "YELLOW", "ORANGE", "CREAM", "ORANGE", "RED", "WHITE", "BLUE", "WHITE", "BLUE", "BLUE", "BLUE", "GREEN"],
    "TUESDAY": ["ARSH", "BROWN", "GREEN", "BROWN", "BLUE", "BLUE", "BLEW", "PINK", "PINK", "ORANGE", "ORANGE", "RED", "WHITE", "BLUE", "WHITE", "WHITE", "BLUE", "BLUE", "BLUE"],
    "WEDNESDAY": ["GREEN", "YELLOW", "GREEN", "BROWN", "BLUE", "PINK", "RED", "YELLOW", "ORANGE", "RED", "ORANGE", "RED", "BLUE", "BLUE", "WHITE", "BLUE", "BLUE", "WHITE", "WHITE"],
    "THURSDAY": ["BLUE", "BLUE", "GREEN", "WHITE", "BLUE", "BROWN", "PINK", "YELLOW", "ORANGE", "CREAM", "ORANGE", "RED", "WHITE", "BLUE", "WHITE", "BLUE", "BLUE", "BLUE", "GREEN"],
    "FRIDAY": ["GREEN", "WHITE", "GREEN", "BROWN", "BLUE", "BLUE", "BLACK", "WHITE", "ORANGE", "RED", "RED", "RED", "WHITE", "BLUE", "WHITE", "BLUE", "BLUE", "BLUE", "WHITE"]
}
 
allColors = []

# One list
for color in data.values():
    allColors.extend(color)

allColors = [c.replace("BLEW", "BLUE") for c in allColors]
allColors = [c.replace("ARSH", "ASH") for c in allColors]

def analyze_colors(colors):
    colorCount = Counter(colors)

    #mode
    commonColor, commonCount = colorCount.most_common(1)[0]

    #   SORT 
    sortedColors = sorted(colors)
    meanIndex = math.ceil((statistics.mean(range(len(sortedColors)))))
    mean_color = sortedColors[meanIndex]

    #   meian
    median_colour = statistics.median(colors)

    #   vaiance
    frequencyList = list(colorCount.values())
    variance = round(statistics.variance(frequencyList), 2)

    #   probability of red
    prob_red = round(colorCount["RED"] / len(colors),2)
    

    return {
        "color_count":colorCount,
        "most_common": commonColor,
        "mean_color": mean_color,
        "median_color": median_colour,
        "variance": variance,
        "prob_red": prob_red,
    }


def save_to_postgres(array):
    try:
        conn = psycopg2.connect(
            host="127.0.0.1",
            port=5111, 
            database="testdb",
            user="postgres",
            password="env_password"
        )
        cur = conn.cursor()
        cur.execute("CREATE TABLE IF NOT EXISTS colors (color VARCHAR, freq INT) ")

        for color, freq  in array.items():
            cur.execute("INSERT INTO colors (color, freq) VALUES(%s , %s)", (color, freq))
        conn.commit()
        cur.close()
        conn.close()
        print("DB data saved successfully.")
    except Exception as e:
        print("DB could not save to PostgreSQL:", e)

analyze= analyze_colors(allColors)
save_to_postgres(analyze["color_count"])
print(analyze)

def recursive_search(arr, target,low =0, high=None):
    
    # arr= sorted(arr)
    if high is None:
        high = len(arr)-1
    if low>high:
        return False
    mid = (low+ high)//2
    if arr[mid] ==target:
        return True
    elif arr[mid] > target:
        return recursive_search(arr, target, low, mid - 1)
    else:
        return recursive_search(arr, target, mid + 1, high)
    
nums = [1, 3, 5, 7, 9, 11, 15]

print(recursive_search(nums, 8))
#   BINARY CONVERTER
def random_binary_to_decimal():
    num = ""
    binary = num.join(str(random.randint(0, 1)) for _ in range(4))
    decimal = int(binary, 2)
    return binary, decimal

binary, decimal = random_binary_to_decimal()

#   FIBONACCI
def fibonacci(n):
    seq = [0,1]
    while len(seq)<n:
        seq.append(seq[-1]+seq[-2])   
    return seq

fib_sum = sum(fibonacci(50))
print(fib_sum)

def detect_pattern(seq):
    result =""
    for i in range(len(seq)-2):
        if seq[i:i+3] == "111":
            result+="1"
        else:
            result+="0"
    return result

seq = "0101101011101011011101101000111"
result = detect_pattern(seq)

print("input =", seq ,"\noutput = ", result)   