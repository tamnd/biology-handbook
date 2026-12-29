---
title: Nửa tốc độ và tốc độ cực đại
source: content/M1-proteins-and-enzymes/11-measuring-speed/04-half-speed-and-top-speed.md
source_hash: "84912cf7"
translator: agent:m1-ch11
reviewed_by: ""
---

Một lát bánh mì trở thành glucose trong máu bạn. Trước bữa ăn, máu có khoảng \qty{5}{mmol/L} glucose. Sau bữa ăn, con số ấy tăng lên trong một hai giờ. Bên trong tế bào, trước hết glucose nhận một phosphate, và có hai loại enzyme làm được việc đó. Phần lớn tế bào của cơ thể có một hexokinase đạt nửa tốc độ cực đại ở khoảng 0,05 đến \qty{0.2}{mmol/L} glucose. Gan và tuyến tuỵ có một loại cần khoảng \qty{8}{mmol/L} [@matschinsky2019]. Nó tên là *glucokinase*.

Cùng một phản ứng, nhưng có một con số khác nhau khoảng tám mươi lần. Con số ấy nói gì?

## Cơ chất ở nửa tốc độ

::: definition def:m1-11-michaelis-constant (Hằng số Michaelis) {lean="none: a term of biochemistry; what it gives at half speed is the proposition below"}
**Hằng số Michaelis** $K_\mathrm{M}$ của một enzyme với một cơ chất là hằng số trong [[michaelis-menten-equation|phương trình Michaelis-Menten]]. Nó là một nồng độ, và nó được ghép từ các hằng số tốc độ: $K_\mathrm{M} = (k_{-1} + k_2)/k_1$.
:::

::: proposition prop:m1-11-half-vmax (Nửa tốc độ ở hằng số Michaelis)
Cho $V_\mathrm{max} > 0$ và $K_\mathrm{M} > 0$, và cho tốc độ là $v = V_\mathrm{max}[\text{S}]/(K_\mathrm{M} + [\text{S}])$. Khi $[\text{S}] = K_\mathrm{M}$, tốc độ là $V_\mathrm{max}/2$.
:::

::: proof
Đặt $K_\mathrm{M}$ vào chỗ của $[\text{S}]$. Tốc độ là $V_\mathrm{max} K_\mathrm{M}/(K_\mathrm{M} + K_\mathrm{M})$. Mẫu số là $2K_\mathrm{M}$, khác không, nên $K_\mathrm{M}$ triệt tiêu và còn lại $V_\mathrm{max}/2$.
:::

Vậy bạn có thể đọc $K_\mathrm{M}$ từ một đường cong: đi tới nửa chiều cao cực đại rồi nhìn xuống. Từ cùng công thức ấy có thêm nhiều điểm khác. Hãy đo cơ chất bằng đơn vị $K_\mathrm{M}$ và gọi số đó là $x$. Khi ấy phần của tốc độ cực đại là $x/(1 + x)$.

| Cơ chất, theo đơn vị $K_\mathrm{M}$ | 0,1 | 0,5 | 1 | 3 | 9 | 99 |
| --- | --- | --- | --- | --- | --- | --- |
| Phần của tốc độ cực đại | 0,09 | 0,33 | 0,50 | 0,75 | 0,90 | 0,99 |

Để đi từ 10 phần trăm tới 90 phần trăm tốc độ cực đại, bạn cần cơ chất nhiều gấp 81 lần, từ một phần chín $K_\mathrm{M}$ tới chín lần $K_\mathrm{M}$. Đường cong lên tới trần một cách chậm chạp. Nếu bạn đoán $V_\mathrm{max}$ từ điểm cao nhất đã đo, bạn đoán quá thấp.

## Hai enzyme cho một loại đường

::: example ex:m1-11-bread (Trước và sau lát bánh mì)
Cho hexokinase có $K_\mathrm{M}$ = \qty{0.1}{mmol/L} và glucokinase \qty{8}{mmol/L}. Cho cả hai vào ống nghiệm, lần đầu với \qty{5}{mmol/L} glucose rồi sau đó với 10.

*Hexokinase.* $5/(0.1 + 5) = 0.98$, và $10/(0.1 + 10) = 0.99$. Cả hai lần nó chạy gần tốc độ cực đại và không nhận ra lát bánh mì.

*Glucokinase.* $5/(8 + 5) = 0.38$, và $10/(8 + 10) = 0.56$. Sau bữa ăn nó làm việc nhanh gấp rưỡi.
:::

@fig:m1-11-two-sugar-enzymes cho thấy điều này có nghĩa gì trong cơ thể. Trong một tế bào não, $K_\mathrm{M}$ thấp giữ cho enzyme làm việc ngay cả khi glucose hiếm. Trong những tế bào tuyến tuỵ tiết insulin, glucokinase làm việc như một cảm biến: nhiều đường hơn, tốc độ cao hơn [@matschinsky2019]. Nếu bạn đã dự đoán rằng $K_\mathrm{M}$ thấp là tốt hơn, hãy hỏi: tốt hơn cho việc gì? Một enzyme lúc nào cũng đầy thì không thể báo cho bạn rằng có thêm đường.

::: figure fig:m1-11-two-sugar-enzymes {fig=m1-11-two-sugar-enzymes width=0.95 alt="Đồ thị phần của tốc độ cực đại theo glucose từ 0 đến 20 milimol mỗi lít. Đường cong của hexokinase lên gần như thẳng đứng và ở gần 1. Đường cong của glucokinase lên chậm, với 0,38 ở 5 và 0,56 ở 10 milimol mỗi lít."}
Hai enzyme làm cùng một phản ứng, tính bằng phương trình Michaelis-Menten. Hexokinase đầy ở mọi mức glucose của máu. Glucokinase đi theo mức ấy. Đường cong đo được của glucokinase hơi có hình chữ S ở đầu bên trái, điều mà định luật đơn giản không cho thấy.
:::

## Nó có phải là hằng số liên kết không?

Người ta dễ đọc $K_\mathrm{M}$ như độ chặt của cái nắm: số thấp, giữ chặt. Hãy nhìn công thức. [[dissociation-constant|Hằng số phân li]] của phức chất, $K_\mathrm{d}$, là tỉ số giữa việc rời ra và việc đến với nhau, $k_{-1}/k_1$. Hằng số Michaelis có thêm một số hạng:

$$ K_\mathrm{M} = \frac{k_{-1} + k_2}{k_1} = K_\mathrm{d} + \frac{k_2}{k_1}. $$ {#eq:m1-11-km-and-kd}

Cơ chất rời enzyme theo hai lối, và $K_\mathrm{M}$ tính cả hai. Nếu bước phản ứng chậm so với đường trở lại, $k_2$ hầu như không đáng kể và $K_\mathrm{M}$ gần bằng $K_\mathrm{d}$. Đó là điều Michaelis và Menten đã giả định. Nếu bước phản ứng nhanh, $K_\mathrm{M}$ lớn hơn, và có thể lớn hơn nhiều.

::: example ex:m1-11-peroxidase-grip (Peroxidase giữ chặt hơn vẻ ngoài)
Với peroxidase, Chance tìm được $k_1$ là $1.2 \times 10^{7}$ lít mỗi mol trong một giây, còn đường trở lại chậm hơn 0,2 mỗi giây [@chance1943].

*Hằng số liên kết.* $K_\mathrm{d}$ nhiều nhất là $0.2/(1.2 \times 10^{7}) = 1.7 \times 10^{-8}$ mol mỗi lít, hay \qty{0.017}{µmol/L}.

*Hằng số Michaelis.* Nó là 0,44.

*So sánh.* $0.44/0.017 = 26$. Nếu bạn lấy $K_\mathrm{M}$ làm hằng số liên kết, bạn đã sai 26 lần hoặc hơn. Gần như mọi peroxide ngồi vào enzyme này đều phản ứng và không rời ra nữa.
:::

Vậy $K_\mathrm{M}$ là lượng cơ chất ở nửa tốc độ. Muốn biết độ chặt, hãy đo sự liên kết.

## Tốc độ cực đại thuộc về cái bình

*Tốc độ cực đại* $V_\mathrm{max}$ là $k_2 E_0$. Trong nó có enzyme. Cho enzyme nhiều gấp đôi thì $V_\mathrm{max}$ gấp đôi. Trong $K_\mathrm{M}$ chỉ có các hằng số tốc độ, nên nó phải giữ nguyên.

Ba thí nghiệm của năm 1913 thử điều này. Chúng dùng enzyme theo tỉ lệ khoảng 1 : 2 : 1. Hãy khớp từng thí nghiệm (Mục 6 nói cách làm, và vì sao bình cuối của hai thí nghiệm bị bỏ ra).

| Thí nghiệm | Enzyme | $V_\mathrm{max}$, độ mỗi phút | $K_\mathrm{M}$, mmol/L |
| --- | --- | --- | --- |
| 1 | 1 | 0,039 | 18 |
| 2 | 2 | 0,080 | 18 |
| 4 | 1 | 0,040 | 21 |

Tốc độ cực đại đi theo enzyme. Hằng số Michaelis giữ nguyên, với sai số khoảng 3 ở thí nghiệm cuối, vốn chỉ có năm điểm (@fig:m1-11-same-half-point).

::: figure fig:m1-11-same-half-point {fig=m1-11-same-half-point width=1 alt="Tốc độ, độ mỗi phút, theo sucrose từ 0 đến 400 milimol mỗi lít. Các hình tròn đặc cho đủ lượng enzyme đi theo một đường cong nằm ngang gần 0,08. Các hình vuông rỗng và tam giác rỗng cho nửa lượng đi theo hai đường cong gần 0,04. Một đường chấm ở 18 milimol mỗi lít gặp mỗi đường cong ở nửa chiều cao của nó."}
Ba thí nghiệm: hình tròn với đủ lượng enzyme, hình vuông và tam giác với nửa lượng. Chiều cao của đường cong tăng gấp đôi theo enzyme, còn điểm nửa đứng nguyên chỗ cũ, gần \qty{18}{mmol/L}. Các điểm là của Michaelis và Menten [@michaelis1913], còn các đường cong do chúng tôi khớp.
:::

::: check chk:m1-11-read-km
Một đường cong của tốc độ theo cơ chất nằm ngang ở 60 đơn vị. Nó đi qua 15 đơn vị ở \qty{2}{mmol/L}. $K_\mathrm{M}$ bằng bao nhiêu?
:::
