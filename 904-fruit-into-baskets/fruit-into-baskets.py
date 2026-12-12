class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        start = 0 
        end = 0 
        seen_fruits = {}
        items_in_basket = 0
        best = 0
        for index, character in enumerate(fruits):
            if character not in seen_fruits:
                if len(seen_fruits)>1:
                    lowest_key = min(seen_fruits, key=seen_fruits.get)
                    lowest_value = seen_fruits.pop(lowest_key)
                    # items_in_basket -= lowest_value + 1
                    items_in_basket = index - lowest_value
                    seen_fruits[character] = index
                    # items_in_basket +=1
                else:
                    seen_fruits[character] = index
                    items_in_basket +=1
            else:
                seen_fruits[character] = index
                items_in_basket +=1
            best = max(items_in_basket, best)
        return best
