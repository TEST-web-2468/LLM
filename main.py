from gensim.models import Word2Vec
from gensim.test.utils import common_texts
import math
import sys
import matplotlib
matplotlib.use('Agg')

import matplotlib.pyplot as plt
import numpy as np




ip = str(input("Enter Text\n"))
sentences = []
print(common_texts)
v = common_texts[0]
sentences.append(v)



model = Word2Vec(common_texts, vector_size=1000, window=100, min_count=1, workers=4)



def similarity_func(inp1 , inp2):
  p1 = model.wv[inp1]
  p2= model.wv[inp2]
  p = 0
  for i in range(len(p1)):
      p+= p1[i] * p2[i]
  return math.exp(p)/(math.exp(p) + 1)



def baye_function():


  l = 0
  for i in range(len(v)):
    for i2 in range(len(v)):
      lp = similarity_func(v[i] , v[i2])
      l += lp
  return l


print(baye_function())




def softmax(x):
  """Compute softmax values for each sets of scores in x."""
  # Subtract the maximum value for numerical stability
  e_x = np.exp(x - np.max(x))
  return e_x / e_x.sum()



def single_word(word):
  r = []
  for i2 in range(len(v)):
      lp = similarity_func(word , v[i2])
      r.append(lp)
  return r







def plot_probability(word):
  l = 0
  x0 = []
  y0 = []
  for i in range(len(v)):
    x0.append(v[i])
  x = x0
  y = single_word(word)
  plt.bar(x,y , width = 0.1)
  plt.savefig('graph.png')

plot_probability(ip)