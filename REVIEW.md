# Revision cards · Hinglish

Har attempt ke baad ek example bina code dekhe explain karo. Do din aur phir ek hafte baad wahi sawaal dobara try karo.

| Days | Pattern | Interview mein kya bolna hai | Dry run |
|---|---|---|---|
| 1–2 | Hash map | Pehle complement check karo, phir current index store karo. Ek hi index do baar use nahi hoga. | [3,3], target 6 |
| 3–5 | Prefix sum | Agar current sum S hai, toh pehle S−k jitni baar aaya, utne valid subarrays mile. Zero prefix ek baar pehle se rakho. | [1,−1,1], k=1 |
| 6–7 | Two pointers | Sorted pair ka sum chhota hai toh left badhao. Right ghataane se sum aur chhota hoga. | [1,4,7], target 11 |
| 8–10 | Sliding window | Right se add karo aur condition tootne par left se hatao. Minimum sum ka ye logic negative numbers ke saath fail ho sakta hai. | [2,3,4], target 7 |
| 11–13 | Binary search | Koko ki speed badhegi toh hours nahi badhenge. Pehli valid speed search karo. | [3,6,7,11], 8 hours |
| 14–15 | Linked list | Link reverse karne se pehle next node yaad rakho. Warna baaki list kho doge. | 1 → 2 → 3 |
| 16–17 | Stack | Temperature stack mein pending indices rakho. Garam din milte hi index difference answer hai. | [70,68,71] |
| 18–20 | BFS | Level shuru hote hi queue ka size fix karo. Naye children next level ke hain. | Root 2, children 1 aur 3 |
| 21–23 | Graph | Flood fill mein node ko stack mein daalte waqt mark karo, taaki duplicate entry na bane. | Diagonal par do islands |
| 24–25 | Backtracking | Ek choice lo, recursively explore karo, phir undo karo. Answer mein path ki copy daalo. | [2,3,7], target 7 |
| 26–28 | DP | House Robber mein ya toh current ghar skip karo ya do ghar pehle ke best mein current amount jodo. | [2,7,9,3,1] |
| 29–30 | Greedy | Maximum non-overlapping intervals ke liye sabse pehle finish hone wala interval lo. Agle interval ke liye zyada jagah bachegi. | [1,4], [2,3], [3,5] |
