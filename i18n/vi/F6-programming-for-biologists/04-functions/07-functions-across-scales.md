---
title: Hàm qua các thang bậc
source: content/F6-programming-for-biologists/04-functions/07-functions-across-scales.md
source_hash: "40f76eab"
translator: agent:f6-ch04
reviewed_by: ""
---

Một hàm không bận tâm đầu vào lớn hay nhỏ. Vậy hãy để `ballSizes` của @sec:what-goes-in-and-what-comes-out đi dạo qua thế giới sống, từ một ribosome rộng $\qty{25}{nm}$ tới trứng của loài ếch *Xenopus laevis*, rộng hơn một milimét [@milo2015]. Một hàm nhỏ in một hàng cho mỗi lần gọi: bề rộng tính bằng µm, diện tích bề mặt cho mỗi $\qty{1}{\micro m^3}$ thể tích, và tên. Các tên lần lượt là ribosome, vi khuẩn tròn, nấm men, trứng người và trứng ếch.

```text file=examples/F6/c04balls/session.txt region=run
$ go run .
0.025  240.0000  ribosome
1  6.0000  round bacterium
5  1.2000  yeast
120  0.0500  human egg
1250  0.0048  frog egg
```

Hãy đọc cột thứ hai từ trên xuống. Bề rộng tăng 50 000 lần, và phần bề mặt dành cho mỗi mẩu thể tích giảm đúng bấy nhiêu lần. Diện tích bề mặt là $\pi d^2$ và thể tích là $\pi d^3/6$, nên tỉ số của chúng là $6/d$. @fig:f6-04-across-scales vẽ tỉ số ấy.

::: figure fig:f6-04-across-scales {fig=f6-04-across-scales width=1 alt="Khung a, ba tế bào ở cùng một tỉ lệ: trứng người chiếm đầy khung, tế bào nấm men là một chấm, và vi khuẩn là một đốm li ti. Khung b, một đồ thị có luỹ thừa của mười trên cả hai trục: diện tích bề mặt cho mỗi micrômét khối theo bề rộng. Năm điểm nằm trên cùng một đường thẳng đi xuống: ribosome 240, vi khuẩn 6, nấm men 1,2, trứng người 0,05 và trứng ếch 0,0048."}
Ở (a), ba tế bào vẽ theo cùng một tỉ lệ. Ở (b), một hàm được gọi năm lần: rộng gấp mười thì mỗi mẩu thể tích chỉ còn một phần mười bề mặt.
:::

Với một tế bào sống, cột thứ hai là chuyện thức ăn và không khí, những thứ đi vào qua bề mặt. Với cùng một khoảng chứa, vi khuẩn có cửa rộng gấp năm lần tế bào nấm men. Trứng ếch có ít cửa đến mức nó không thể sống theo kiểu của một vi khuẩn. Bên trong nó có noãn hoàng, đủ cho những ngày đầu. Sau khi thụ tinh, nó phân chia hết lần này đến lần khác mà không lớn lên, và mỗi lần phân chia tạo ra bề mặt mới.

Bây giờ là các giới hạn. Hàm cho ra 240 với ribosome mà không ngập ngừng. Nhưng ribosome là một khối phân tử, không phải một cái túi đựng thức ăn, nên con số 240 của nó là một sự thật về khối cầu và không nói gì về chuyện ăn uống. Câu hỏi có nghĩa với sinh vật này hay không là phần của bạn.

## Hàm cũng có các thang bậc

Một dòng làm một bước. Một hàm gom vài dòng dưới một cái tên. Một bộ đồ nghề, như `math`, gom những hàm thuộc về nhau, do những người bạn sẽ không bao giờ gặp viết ra. Bạn đã dùng `math.Log2` mà không nhìn vào bên trong. Một chương trình gọi các hàm từ nhiều bộ đồ nghề và từ chính bạn. Ở thang bậc nào, bạn cũng dùng được một phần khi biết tên, đầu vào, kết quả và các giới hạn của nó.

::: check chk:f6-04-hundred-wide
Một tế bào tảo tròn rộng $\qty{100}{\micro m}$. Hãy tính nhẩm diện tích bề mặt cho mỗi $\qty{1}{\micro m^3}$ thể tích của nó, và nói nó nằm giữa hai hàng nào của kết quả in ra.
:::
