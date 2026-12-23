---
title: Hai khoảng cách bản đồ
source: content/G1-genetics/09-three-genes-at-once/03-the-two-map-distances.md
source_hash: 5aa2f117
translator: agent:g1-c1-09
reviewed_by: ""
---

Thứ tự là $a$, $c$, $b$, nên nhiễm sắc thể có hai khoảng: khoảng I giữa $a$ và $c$, và khoảng II giữa $c$ và $b$. Mỗi khoảng có khoảng cách bản đồ riêng, và bạn đọc nó theo cùng cách như với hai gene: đếm số đời con tái tổ hợp ngang qua khoảng đó, rồi chia cho tổng.

Những lớp nào tái tổ hợp ngang qua khoảng I, giữa $a$ và $c$? Bất kỳ đời con nào có giao tử đã trao đổi chéo ở đâu đó trong khoảng I. Đó là hai lớp trao đổi chéo đơn của khoảng I, là $a$ ở 46 và $b\,c$ ở 42, và cũng là hai lớp trao đổi chéo kép, $a\,b$ ở 6 và $c$ ở 6, vì một trao đổi chéo kép có một trao đổi chéo ở khoảng I cũng như ở khoảng II. Đây là bước làm người ta vấp: các trao đổi chéo kép là tái tổ hợp ở cả hai khoảng, nên chúng tính vào cả hai khoảng cách.

Vậy số thể tái tổ hợp ngang qua khoảng I là $46 + 42 + 6 + 6 = 100$, và khoảng cách bản đồ là
$$ r_{1} = \frac{46 + 42 + 6 + 6}{1000} = \frac{100}{1000} = 0.10, $$
tức là 10 đơn vị bản đồ. Với khoảng II, giữa $c$ và $b$, các thể tái tổ hợp là hai lớp trao đổi chéo đơn $a\,c$ ở 95 và $b$ ở 93, cộng với cùng hai lớp trao đổi chéo kép, 6 và 6:
$$ r_{2} = \frac{95 + 93 + 6 + 6}{1000} = \frac{200}{1000} = 0.20, $$
tức là 20 đơn vị bản đồ. Bản đồ được vẽ trong @fig:g1-09-map-build.

::: figure fig:g1-09-map-build {fig=g1-09-map-build width=0.95 alt="Một bản đồ liên kết vẽ thành một đường ngang với ba gene đánh dấu trên đó: a bên trái, c ở giữa, b bên phải. Khoảng cách từ a đến c được ghi khoảng một, 10 đơn vị bản đồ; khoảng cách từ c đến b được ghi khoảng hai, 20 đơn vị bản đồ. Dưới khoảng một một chú thích ghi a đến c, 100 trên 1000, bằng 0.10. Dưới khoảng hai một chú thích ghi c đến b, 200 trên 1000, bằng 0.20. Một dòng dọc theo đáy ghi a đến b, 30 đơn vị bản đồ tất cả."}
Bản đồ từ các phép đếm. Khoảng I, giữa $a$ và $c$, chứa 100 thể tái tổ hợp trong 1000, nên nó rộng 10 đơn vị bản đồ. Khoảng II, giữa $c$ và $b$, chứa 200, nên nó là 20 đơn vị bản đồ. Hai cái cộng lại thành 30 đơn vị bản đồ từ $a$ đến $b$.
:::

Hai khoảng ra 10 và 20 đơn vị bản đồ, nên $a$ và $b$ cách nhau 30 đơn vị bản đồ dọc theo nhiễm sắc thể. Hãy nhớ con số 30 đó. Nếu bạn đã đo $a$ và $b$ như một đôi, bỏ qua $c$ ở giữa, bạn sẽ không ra 30. Bạn sẽ đếm là tái tổ hợp mỗi đời con mà hai gene ngoài của nó, $a$ và $b$, đã tách ra, và các trao đổi chéo kép không làm thế: một trao đổi chéo ở cả hai khoảng đưa các gene ngoài trở lại cách ghép đôi bố mẹ của chúng. Phần sau theo khoảng chênh này, giữa 30 đơn vị bản đồ mà bản đồ nói và con số nhỏ hơn mà một phép đếm hai gene của $a$ và $b$ sẽ cho.

::: check chk:g1-09-both-intervals
Vì sao các lớp trao đổi chéo kép được tính vào thể tái tổ hợp của cả khoảng I lẫn khoảng II? Hai khoảng cách của bạn sẽ ra bao nhiêu nếu bạn quên không đếm chúng?
:::

::: check chk:g1-09-add-up
Hai khoảng ra 10 và 20 đơn vị bản đồ. Một học sinh đo $a$ và $b$ trực tiếp, như một đôi, và ra 27.6 đơn vị bản đồ, không phải 30. Học sinh sai, hay có điều gì khác đang xảy ra? (Bạn sẽ trả lời đầy đủ ở phần sau.)
:::
