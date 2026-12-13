"""
Exercise 4 (NumPy). Daily high temperatures for two weeks, in Celsius:
Use NumPy operations only -- no for loops! Print each answer.

  a) Convert all temperatures to Fahrenheit (F = C * 9/5 + 32), rounded to 1 decimal.
  b) Average, lowest and highest temperature in Celsius.
  c) How many days were above 25 C?
  d) On which day number (1-14) was it hottest?  (hint: argmax() is 0-based)
  e) Print only the temperatures between 20 and 25 C (inclusive).
  f) Reshape into a 2 x 7 array (week x day) and print each week's average.
     (hint: temps.reshape(2, 7) and the axis= argument)
  g) Day 9's sensor failed: set temps_with_gap[8] = np.nan and compute
     the average that ignores the missing day.
"""
import numpy as np

temps = np.array([22.5, 24.1, 26.3, 27.8, 25.0, 21.2, 19.8,
                  20.4, 23.9, 28.6, 29.1, 26.7, 24.4, 22.0])

# your code here
# a) Convert all temperatures to Fahrenheit (F = C * 9/5 + 32), rounded to 1 decimal.
for temp in temps:
    FH = round(temp * 9/2 + 32,1)
    print(f"{temp} celsius is {FH} Fahrenheit.")

# b) Average, lowest and highest temperature in Celsius.
sum = 0
for temp in temps:
    sum += temp 
print(f"Average temperature:", round(sum/len(temps),1))
print(f"The highest temperature:", max(temps))
print(f"The lowest temperature:", min(temps))
# c) How many days were above 25 C?
days = 0
for temp in temps:
    if temp > 25:
        days +=1
print(f"Days of temperature higher than 25:",days)
# d) On which day number (1-14) was it hottest?  (hint: argmax() is 0-based)
print(f"{np.argmax(temps)}th day is the hottest day")

# e) Print only the temperatures between 20 and 25 C (inclusive).
for temp in temps:
    if temp >=20 and temp <=25:
        print(f"Temperature between 20 and 25:", temp)
# f) Reshape into a 2 x 7 array (week x day) and print each week's average.
wd = temps.reshape(2,7)
print(f"Week by Day Temperature:", wd)
# g) Day 9's sensor failed: set temps_with_gap[8] = np.nan and compute
#   the average that ignores the missing day.
temps_with_gap = temps.astype(float).copy()
temps_with_gap[8]=np.nan
avg_temp = np.nanmean(temps_with_gap)
print(f"Average temperature with gap:", round(avg_temp,2))