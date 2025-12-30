# Search(pattern,string,flag)

'''import re

pattern = "apple"
if re.search(pattern, "ballapple"):
    print("true")
else:
    print("false")'''

#match(pattern,string,flag)

import re
pattern = "apple"
if re.match(pattern, "appleball"):
    print("true")   
else:
    print("false")