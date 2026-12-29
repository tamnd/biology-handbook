---
title: Bài tập
source: content/M1-proteins-and-enzymes/04-helices-sheets-and-turns/exercises.md
source_hash: "0d57d70f"
translator: agent:m1-ch04
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ. Bài nào dùng số đặt ra thì có nói rõ. Hãy lấy độ nâng của một xoắn là 0,15 nm, của một sợi là 0,34 nm, và 3,6 gốc cho một vòng.

::: exercise exr:m1-04-which-bond-turns {level=1 kind=context}
Một đoạn khung gồm lần lượt N, $\mathrm{C_\alpha}$, C, N, $\mathrm{C_\alpha}$. Hãy gọi tên từng liên kết trong bốn liên kết và nói nó có quay dễ dàng không. Với mỗi liên kết quay được, hãy gọi tên góc.
:::

::: exercise exr:m1-04-a-helix-of-24 {level=1 kind=computation}
Một xoắn alpha có 24 gốc. Nó dài bao nhiêu, có bao nhiêu vòng, và có bao nhiêu liên kết hydrogen của riêng nó?
:::

::: exercise exr:m1-04-points-on-the-map {level=1 kind=context}
Bốn gốc có các góc $\phi$ và $\psi$ như sau: A, $-65$ và $-40$; B, $-120$ và $130$; C, $85$ và $5$; D, $-60$ và $120$. Với mỗi gốc, hãy nói nó có thể ở đâu: trong một xoắn, trong một sợi, ở chỗ 2 của một khúc ngoặt kiểu II, hay ở chỗ 3 của một khúc ngoặt kiểu II. Gốc nào có nhiều khả năng là glycine nhất?
:::

::: exercise exr:m1-04-through-the-membrane {level=1 kind=estimation}
Phần giữa kị nước của một màng dày khoảng \qty{3}{nm}. Một chuỗi cần bao nhiêu gốc để đi qua nó dưới dạng xoắn, và bao nhiêu gốc dưới dạng sợi? Hình nào trong hai hình có thể đi qua mà không cần bạn ghép ở ngoài cho các nhóm NH và CO của nó?
:::

::: exercise exr:m1-04-parallel-or-not {level=1 kind=data}
Một chương trình liệt kê các liên kết hydrogen giữa các sợi. Số thứ nhất là gốc đưa NH của mình ra, và số thứ hai là gốc có CO nhận lấy nó.

1. Cặp sợi thứ nhất: 42 đến 55, 55 đến 42, 44 đến 53, 53 đến 44.
2. Cặp sợi thứ hai: 6 đến 52, 54 đến 6, 8 đến 54.

Cặp nào song song và cặp nào đối song? Hãy nói các con số cho thấy điều đó thế nào.
:::

::: exercise exr:m1-04-leaning-table {level=2 kind=data}
Trong mười protein của chúng tôi, 682 trong 2 174 gốc là xoắn. Trong 236 alanine có 101 là xoắn, trong 96 glutamic acid có 52, trong 157 valine có 57, và trong 187 glycine có 23.

1. Hãy tính tỉ số cho từng loại: phần của gốc ấy nằm trong xoắn, chia cho phần của mọi gốc nằm trong xoắn.
2. Xếp bốn loại theo thứ tự. Thứ tự ấy có khớp với các cái giá trong bảng ở @sec:which-residue-goes-where không?
3. Valine có tỉ số trên 1, dù nó tốn năng lượng trong một xoắn. Hãy nêu một lí do có thể có.
:::

::: exercise exr:m1-04-tilt-of-the-hair {level=2 kind=computation}
Một thứ lặp lại với chiều dài $d$ dọc theo sợi cho ra vết của nó khi sợi được đặt nghiêng khỏi vị trí thẳng đứng một góc $\theta$ với $\sin\theta = \lambda/(2d)$. Tia X có bước sóng $\lambda = 0.154$ nm.

1. Tính góc cho $d = 0.15$ nm.
2. Tính góc cho $d = 0.54$ nm.
3. Vì sao những bức ảnh với sợi lông gần như thẳng đứng cho thấy các vòng của đường cuộn mà bỏ sót từng gốc một?
:::

::: exercise exr:m1-04-price-of-cis {level=2 kind=computation}
Trước proline, 6,5 trong 100 liên kết là cis; trước các gốc khác, 17 trong 31 005. Giả sử cis và trans cân bằng với nhau ở \qty{298}{K}, nơi $RT = 2.48$ kJ/mol. Hiệu năng lượng là $RT \ln(\text{trans}/\text{cis})$.

1. Tính nó cho trường hợp trước proline.
2. Tính nó cho trường hợp trước các gốc khác.
3. Nêu một lí do khiến phép đếm trong các protein đã gấp không phải là thước đo công bằng cho cân bằng này.
:::

::: exercise exr:m1-04-design-a-helix {level=2 kind=context}
Hãy thiết kế một chuỗi 14 gốc có thể tạo thành một xoắn có một phía kị nước và một phía phân cực. Chỉ dùng leucine (L), alanine (A), lysine (K) và glutamic acid (E). Hãy vẽ bánh xe, viết trình tự, và nói bạn đã làm gì ở hai đầu.
:::

::: exercise exr:m1-04-link-length {level=3 kind=derivation}
Các carbon alpha của một xoắn nằm trên một hình trụ bán kính $r$. Từ carbon này đến carbon kế tiếp, góc là $\theta$ và độ nâng là $h$.

1. Chứng tỏ rằng khoảng cách $d$ giữa hai láng giềng thoả $d^2 = 4r^2 \sin^2(\theta/2) + h^2$.
2. Với xoắn alpha, $\theta = 100$ độ, $h = 0.15$ nm và $r = 0.23$ nm. Tính $d$. Bạn gặp lại con số nào của chương này?
3. Có thể xem một sợi như một xoắn có hai gốc trong một vòng và $h = 0.34$ nm. Khoảng cách $d$ phải như cũ. Tính bán kính của nó.
:::

::: exercise exr:m1-04-count-it-yourself {level=3 kind=data}
Mở tệp `angles.csv` của bộ dữ liệu `backbone-geometry`. Nó liệt kê 2 174 gốc cùng các góc của chúng.

1. Đếm các gốc có $\phi$ lớn hơn 0 cho từng loại amino acid. Hai loại nào có phần lớn nhất?
2. Một người nói: "Một điểm ở nửa phải mà không phải glycine là một lỗi của phép đo." Hãy xét câu này bằng phép đếm của bạn. Mười protein ấy được chọn như thế nào?
:::

::: exercise exr:m1-04-proline-experiment {level=3 kind=context}
Bạn cho rằng một proline ở giữa xoắn của GB1 làm hỏng protein, còn một proline ở chỗ bắt đầu của xoắn thì không.

1. Viết lời tiên đoán cho từng protein trong hai protein đã thay đổi, với lí do rút từ các liên kết hydrogen.
2. Nêu một protein thứ ba mà bạn cần làm đối chứng, vì thay đổi nào cũng có thể gây hại.
3. Có thể làm nóng protein cho đến khi nó mở ra và đo nhiệt độ ấy. Hãy nói kết quả nào sẽ chống lại ý của bạn.
4. Nêu một điều mà thí nghiệm này không cho biết được.
:::
