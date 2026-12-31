class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dict1 = {}
        dict2 = {}
        
        if t ==s:
            return True

        for i in s:
            #print(f"this is i {i}")
            if i not in dict1:
                dict1[i] = 1
            else:
                dict1[i] = (dict1[i] + 1)
            #print(dict1)

           
        for i in t:
            #print(f"this is i {i}")
            if i not in dict2:
                dict2[i] = 1
            else:
                dict2[i] = (dict2[i] + 1)
            #print(dict2)



        
        
        if dict1 == dict2:
             return True
        else:
             return False 
      
                   
     
                