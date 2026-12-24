#!/usr/bin/env python
# coding: utf-8

# # Performance Comparison
# ## For Loop vs List Comprehension

# In[1]:


numbers = list(range(10000))


# ## Traditional For Loop

# In[2]:


def for_loop():
    result = []
    for number in numbers:
        result.append(number ** 2)
    return result

get_ipython().run_line_magic('timeit', 'for_loop()')


# ## List Comprehension

# In[3]:


def list_comprehension():
    return [number ** 2 for number in numbers]

get_ipython().run_line_magic('timeit', 'list_comprehension()')


# In[4]:


print(for_loop() == list_comprehension())  


# ## Notebook vs Python File
# 
# 1. Notebooks are useful for interactive data analysis.
# 2. Notebooks combine code, explanations and outputs.
# 3. Python files are suitable for automation.
# 4. Python files are preferred for reusable programs.
