---
title: Đọc Python qua các thang bậc
source: content/F6-programming-for-biologists/14-reading-python/07-reading-python-across-scales.md
source_hash: "bad3bb36"
translator: agent:f6-ch14
reviewed_by: ""
---

Một dòng chương trình không biết thứ mà nó đếm to đến đâu. Đây là cùng một bước, một câu hỏi cho mỗi giá trị rồi trung bình của các câu trả lời, làm trên một đoạn DNA, trên một bức ảnh và trên ba con chim:

```python file=examples/F6/c14scales/scales.py.txt region=scales
import numpy as np

letters = np.array(list("ATGCGCTA"))
print((letters == "G").mean())  # share of G in a piece of DNA

photo = np.array([[12, 14, 13], [15, 90, 88], [11, 92, 95]])
print((photo > 50).mean())  # share of the photograph with cell

mass = np.array([3750, 3800, 3250])
print(mass.mean(), "g")  # mean of three birds
```

```text file=examples/F6/c14scales/session.txt region=run
$ python3 scales.py
0.25
0.4444444444444444
3600.0 g
```

**Các chữ cái của DNA.** `letters == "G"` hỏi từng chữ trong tám chữ xem nó có phải là G không. Khi bạn lấy trung bình của `True` và `False`, `True` tính là 1 và `False` tính là 0. Vậy số trung bình là tỉ lệ của chữ G: hai trong tám, 0,25. Chương 8, Trình tự, làm việc này dọc theo 48 502 chữ cái của một virus.

**Một tế bào trong ảnh chụp.** `photo` là một bảng số nhỏ, và mỗi số là độ sáng ở một điểm. Ví dụ có chín điểm với những con số bịa ra. Bốn điểm sáng hơn 50, nên 4/9 bức ảnh là tế bào. Một mảng có thể có hàng và cột, và phép toán đi qua tất cả.

**Ba con vật.** Trung bình của các khối lượng, `3600.0 g`, là con số của chương này.

**Một quần tụ, và cả một bờ biển.** Các nhóm của bảng chim cánh cụt là các loài. Trong tệp có hai nước, chúng là những chiếc tổ của một bờ biển. Dòng có `groupby` vẫn như cũ.

Các chương trình ở ba thang bậc trông giống nhau, và đó vừa là ích lợi vừa là mối nguy của chúng. Cái máy chấp nhận `(photo > 50).mean()` cho một bức ảnh, cho các khối lượng và cho các số trong danh bạ điện thoại. Con số nghĩa là gì, đơn vị của nó là gì, và 50 có phải là một ngưỡng tốt không, không chỗ nào trong dòng ấy nói cả. Một dòng ngắn cần một câu văn đứng cạnh: cái gì được đếm, tính bằng gì, và vì sao lấy ngưỡng này. Một cuốn sổ tay tính toán có chỗ cho câu văn ấy, và đó là điều hay nhất ở nó.
