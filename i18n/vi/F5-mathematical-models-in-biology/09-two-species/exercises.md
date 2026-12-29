---
title: Bài tập
source: content/F5-mathematical-models-in-biology/09-two-species/exercises.md
source_hash: "bcaf223c"
translator: agent:f5-ch09
reviewed_by: ""
---

"Đàn thỏ của ví dụ" có $a = 0.8$, $b = 0.04$, $c = 0.5$ và $d = 0.01$, với $x$ tính bằng thỏ trên mỗi kilômét vuông, $y$ bằng linh miêu trên mỗi 100 kilômét vuông và thời gian bằng năm. Một máy tính bỏ túi là đủ cho mọi bài.

::: exercise exr:f5-09-aphids-in-words {level=1 kind=context}
Bọ rùa ăn rệp trên một cây đậu. Có người viết $dx/dt = 0.3 x - 0.1 x y$ và $dy/dt = 0.002 x y - 0.1 y$ cho $x$ con rệp và $y$ con bọ rùa trên một cây, với thời gian tính bằng ngày.

1. Nói mỗi số hạng trong bốn số hạng bằng lời.
2. Vẽ các ô và mũi tên, kèm dấu của các mũi tên đứt nét.
3. Nêu hai điều về một cây đậu mà các phương trình bỏ qua.
:::

::: exercise exr:f5-09-two-steps {level=1 kind=computation}
Cho đàn thỏ của ví dụ bắt đầu ở 60 thỏ và 25 linh miêu. Hãy theo dõi cả hai bằng tay trong một năm, với hai bước nửa năm.
:::

::: exercise exr:f5-09-aphid-rest {level=1 kind=computation}
Dùng các phương trình của rệp và bọ rùa trong bài đầu tiên.

1. Chúng đứng yên ở hai con số nào?
2. Một vòng nhỏ dài bao lâu?
:::

::: exercise exr:f5-09-read-the-plane {level=1 kind=context}
Đàn thỏ của ví dụ đứng yên ở 50 thỏ và 20 linh miêu. Với mỗi trạng thái, hãy nói con số nào tăng và con số nào giảm: (a) 80 thỏ, 10 linh miêu; (b) 80 thỏ, 30 linh miêu; (c) 20 thỏ, 30 linh miêu; (d) 50 thỏ, 30 linh miêu.
:::

::: exercise exr:f5-09-fiume-means {level=1 kind=data}
Ở Fiume, phần của cá mập và cá đuối là 21,4; 22,1; 21,2 và 36,4 phần trăm trong các năm 1915 đến 1918. Trong các năm 1920 đến 1923 nó là 16,0; 15,9; 14,8 và 10,7 phần trăm.

1. Tìm cả hai trung bình và tỉ số của chúng.
2. Có một năm nặng cân trong trung bình thứ nhất. Trung bình là bao nhiêu nếu bỏ năm đó?
3. Nêu một nguyên nhân làm phần này thay đổi mà không liên quan gì đến số cá mập ngoài biển.
:::

::: exercise exr:f5-09-lynx-peaks {level=1 kind=data}
Số da linh miêu đạt đỉnh vào các năm 1847, 1856, 1867, 1876, 1886, 1895, 1905, 1914 và 1926.

1. Tìm tám khoảng cách, trung bình của chúng, khoảng ngắn nhất và khoảng dài nhất.
2. Đặc điểm nào của những con số này mà mô hình đơn giản nhất không thể có?
:::

::: exercise exr:f5-09-spray {level=2 kind=context}
Một người làm vườn phun thuốc lên những cây đậu của bài đầu tiên. Thuốc giết rệp và bọ rùa với cùng tốc độ trên mỗi con, 0,1 mỗi ngày.

1. Hãy đoán bằng lời điều gì xảy ra với hai trung bình.
2. Tính cả hai, trước khi phun và khi có phun.
3. Ngày hôm sau khi phun, người làm vườn thấy ít rệp và hài lòng. Vì sao điều này không trái với kết quả của bạn?
:::

::: exercise exr:f5-09-same-loop {level=2 kind=computation}
Với đàn thỏ của ví dụ, hãy tính $V$ tại (100, 20), tại (50; 35,1), tại (50, 15) và tại (20,3; 20), đến ba chữ số thập phân. Ba trạng thái nào có thể nằm trên một vòng? Trạng thái thứ tư nằm trên một vòng lớn hơn hay nhỏ hơn?
:::

::: exercise exr:f5-09-one-species {level=2 kind=derivation}
1. Đưa $y = 0$ vào @eq:f5-09-prey và $x = 0$ vào @eq:f5-09-hunter. Giải cả hai, với điểm bắt đầu $x_0$ hoặc $y_0$.
2. Khi không có thỏ, mất bao lâu thì một nửa số linh miêu của ví dụ chết?
3. Vì sao @prop:f5-09-conserved bỏ hai trường hợp này ra?
:::

::: exercise exr:f5-09-long-lived {level=2 kind=derivation}
Trong một khu rừng, linh miêu sống lâu gấp đôi so với ví dụ, nên $c$ là 0,25 mỗi năm.

1. Thời gian của một vòng nhỏ thay đổi theo hệ số nào?
2. Chuyện gì xảy ra với hai con số đứng yên?
3. Nói bằng lời vì sao kẻ săn mồi sống lâu hơn để lại ít con mồi hơn.
:::

::: exercise exr:f5-09-taps {level=2 kind=computation}
Với một người gõ tìm các miếng giấy nhám, cho $b = 0.1$ và mỗi miếng tìm được tốn $h = 0.02$ phút.

1. Trong một phút tìm được bao nhiêu miếng khi có 10, 100 và 1 000 miếng trên bàn?
2. Mức trần là bao nhiêu?
3. Từ ba số miếng tìm được này, làm sao bạn biết được rằng người đó không tìm mù quáng ra cùng một phần mỗi lần?
:::

::: exercise exr:f5-09-design-a-push {level=2 kind=context}
Bạn có mười hai bể với những kẻ săn mồi trong sinh vật phù du và loài tảo của chúng. Chúng dao động. Hãy lập kế hoạch cho một thí nghiệm quyết định giữa một vòng trung tính và một chu trình giới hạn. Nói bạn thay đổi gì, đối chứng là gì, bạn đo gì, trong bao lâu, và kết quả nào sẽ bác bỏ mỗi ý tưởng.
:::

::: exercise exr:f5-09-full-rest {level=3 kind=derivation}
Trong @eq:f5-09-both kẻ săn mồi biết no.

1. Chứng tỏ rằng con mồi đứng yên ở $x^* = c/(d - c b h)$, và điểm như vậy chỉ tồn tại khi $d > c b h$. Điều kiện này nói gì về một kẻ săn mồi?
2. Tìm $y^*$ theo $x^*$ và $K$.
3. Tính cả hai cho đàn thỏ của ví dụ với $h = 0.25$ và $K = 200$.
:::

::: exercise exr:f5-09-mean-meals {level=3 kind=derivation}
Với cặp đơn giản nhất, cho dấu gạch ngang ở trên chỉ trung bình trong một vòng.

1. Cộng dồn @eq:f5-09-prey trong một vòng và chứng tỏ rằng $a \bar{x} = b \, \overline{x y}$.
2. Suy ra $\overline{x y} = \bar{x} \, \bar{y}$. Điều đó có đúng với hai con số thay đổi bất kì không?
3. Trên một vòng lớn, mỗi năm kẻ săn mồi có ăn nhiều hơn trên một vòng nhỏ không?
:::

::: exercise exr:f5-09-a-tie {level=3 kind=computation}
Trong một thí nghiệm thứ hai, Gause cho một nửa lượng thức ăn và đo thể tích thay cho số lượng. Các mức là $K_1 = 105$ cho *P. aurelia* và $K_2 = 64$ cho *P. caudatum*, và các tốc độ là 1,124 và 0,794 mỗi ngày. Gause lấy $\alpha = 1.64$ và $\beta = 0.61$ [@gause1934].

1. So $\alpha K_2$ với $K_1$, và $\beta K_1$ với $K_2$. Các phương trình nói gì?
2. Trong các ống, *P. aurelia* đã thắng. Mỗi ngày một phần mười chất lỏng bị lấy đi. Hãy thêm một khoản mất $m = 0.1$ mỗi ngày vào cả hai phương trình, và chứng tỏ rằng mỗi $K$ trở thành $K(1 - m/r)$.
3. So lại lần nữa. Vì sao khoản mất này giúp loài tăng nhanh hơn?
:::
