---
title: Lời giải
source: content/G1-genetics/09-three-genes-at-once/solutions.md
source_hash: 791f8dc3
translator: agent:g1-c1-09
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:g1-09-ready
1. Một phép lai phân tích lai cá thể đang xét với một cá thể đồng hợp lặn về các gene đang theo dõi. Thể kiểm chỉ có thể truyền allele lặn, nên mỗi đời con là lặn ở bất cứ chỗ nào thể dị hợp ba cho một allele lặn và thể hiện dạng trội ở bất cứ chỗ nào nó cho một allele trội. Do đó kiểu hình đời con đọc ra giao tử nó nhận từ bố mẹ kia.
2. Trao đổi chéo là sự đổi chỗ các độ dài khớp giữa hai thành viên của một cặp nhiễm sắc thể tương đồng. Nó xảy ra ở kỳ đầu của lần phân bào giảm phân thứ nhất, khi các nhiễm sắc thể tương đồng đã ghép cặp.
3. Hai gene thể hiện liên kết khi chúng nằm trên cùng một nhiễm sắc thể và có xu hướng di truyền cùng nhau. Liên kết làm cho các tổ hợp bố mẹ phổ biến hơn so với phân li độc lập, nên các lớp tái tổ hợp rơi dưới mức một nửa một nửa mà các gene không liên kết cho.
4. Tần số tái tổ hợp là $80/1000 = 0.08$, đại diện cho một khoảng cách bản đồ 8 đơn vị bản đồ.
5. Một giao tử là tái tổ hợp chỉ khi một số lẻ trao đổi chéo rơi vào giữa hai gene. Khi các gene đi xa nhau các trao đổi chéo trở nên nhiều, và một số lẻ cùng một số chẵn trở nên bằng khả năng, nên tần số tái tổ hợp leo không cao hơn một nửa.
:::

## Tự kiểm tra

::: answer chk:g1-09-find-middle
So sánh một lớp bố mẹ với một lớp hiếm nhất. Lớp bố mẹ là $d\,e\,f$ và lớp hiếm nhất là $d\,f$: gene duy nhất khác nhau giữa chúng là $e$, nên $e$ là gene giữa. Thứ tự của ba gene là $d$, $e$, $f$.
:::

::: answer chk:g1-09-why-rarest
Một giao tử trao đổi chéo kép cần một trao đổi chéo ở cả hai khoảng trong cùng một lần giảm phân. Mỗi trao đổi chéo đã hiếm, nên cả hai cùng lúc còn hiếm hơn, điều này làm các lớp trao đổi chéo kép là hai lớp nhỏ nhất trong tám. Nếu một lớp bạn cho là trao đổi chéo kép lại phổ biến như một lớp trao đổi chéo đơn, thì bạn đã sai thứ tự: các trao đổi chéo kép thật luôn là cặp hiếm nhất, nên một lớp phổ biến không thể là một trong chúng.
:::

::: answer chk:g1-09-both-intervals
Một trao đổi chéo kép được tạo với một trao đổi chéo ở khoảng I và một trao đổi chéo ở khoảng II, nên nó tái tổ hợp ngang qua mỗi khoảng và phải được tính vào cả hai khoảng cách. Nếu bạn bỏ chúng ra, khoảng I sẽ ra $(46 + 42)/1000 = 0.088$ và khoảng II ra $(95 + 93)/1000 = 0.188$, cả hai hơi quá ngắn, và hai cái sẽ không còn cho các bề rộng khoảng thật.
:::

::: answer chk:g1-09-add-up
Học sinh không sai, và không có gì hỏng. Một phép đếm trực tiếp các gene ngoài $a$ và $b$ bỏ sót các trao đổi chéo kép, vì một trao đổi chéo ở cả hai khoảng đưa $a$ và $b$ trở lại cách ghép đôi bố mẹ, nên chúng không hiện ra là tái tổ hợp. Tổng từng khoảng một, 30 đơn vị bản đồ, có tính các kép đó và là khoảng cách đúng hơn. Phần sau đo khoảng chênh như sự nhiễu.
:::

::: answer chk:g1-09-coincidence
Độc lập tiên đoán $0.08 \times 0.15 \times 2000 = 24$ trao đổi chéo kép. Hệ số trùng hợp là $c = 18/24 = 0.75$, và sự nhiễu là $1 - c = 0.25$. Vậy ba phần tư số trao đổi chéo kép chờ đợi xuất hiện, và một trao đổi chéo thứ nhất đã loại bỏ một phần tư số thứ hai.
:::

::: answer chk:g1-09-no-interference
Nếu các trao đổi chéo hoàn toàn độc lập, hệ số trùng hợp sẽ là $c = 1$: số trao đổi chéo kép quan sát sẽ khớp với số mà tích tiên đoán. Nếu một trao đổi chéo ở khoảng I làm cho một trao đổi chéo ở khoảng II không thể xảy ra, $c$ sẽ là 0: sẽ không có lớp trao đổi chéo kép nào cả. Các giá trị thật nằm giữa, nơi một số nhưng không phải tất cả các kép chờ đợi xuất hiện.
:::

::: answer chk:g1-09-why-half
Một giao tử là tái tổ hợp đối với hai gene chỉ khi một số lẻ trao đổi chéo rơi vào giữa chúng. Khi các gene xa nhau số trao đổi chéo lớn, và một tổng lẻ cùng một tổng chẵn trở nên bằng khả năng, mỗi cái với cơ hội khoảng một nửa. Nên tần số tái tổ hợp tăng về 0.5 và không hơn, đó cũng là con số mà các gene không liên kết cho.
:::

::: answer chk:g1-09-which-function
Hàm Kosambi, vì nó tính đến sự nhiễu. Ở một tần số tái tổ hợp 0.30 các trao đổi chéo bội bị giấu có vai trò, và Haldane, vốn giả thiết các trao đổi chéo rơi độc lập, sẽ đặt các gene quá xa nhau. Nơi sự nhiễu được biết là mạnh, Kosambi cho khoảng cách gần sự thật hơn.
:::

::: answer chk:g1-09-recall
1. Hai gene chỉ cho một khoảng cách, và một đường thẳng với hai điểm không có điểm giữa. Một gene thứ ba cho một thứ tự, vì hai khoảng ngắn phải cộng lại thành khoảng dài, và nó cho bạn kiểm tra bản đồ.
2. Một phép lai ba điểm theo dõi ba gene liên kết qua một phép lai, một thể dị hợp ba lai với một thể kiểm lặn ba lần. Thể kiểm chỉ truyền allele lặn, nên mỗi đời con thể hiện, ngay trong cơ thể nó, giao tử nó nhận từ thể dị hợp ba.
3. Hai lớp bố mẹ phổ biến nhất; hai lớp trao đổi chéo kép hiếm nhất. Các kép hiếm nhất vì mỗi cái cần một trao đổi chéo ở cả hai khoảng trong cùng một lần giảm phân.
4. So sánh một lớp trao đổi chéo kép với một lớp bố mẹ. Gene duy nhất khác nhau giữa chúng là gene giữa; không cần tính toán.
5. Một trao đổi chéo kép có một trao đổi chéo ở khoảng I và ở khoảng II, nên nó tái tổ hợp ngang qua mỗi khoảng và tính vào cả hai khoảng cách.
6. Vì một phép đếm trực tiếp hai gene ngoài bỏ sót các trao đổi chéo kép: một trao đổi chéo ở cả hai khoảng đưa các gene ngoài trở lại cách ghép đôi bố mẹ, nên chúng không hiện ra là tái tổ hợp ở đó.
7. Sự nhiễu là xu hướng của một trao đổi chéo làm giảm cơ hội của một cái khác ở gần đó. Hệ số trùng hợp là số trao đổi chéo kép quan sát chia cho số chờ đợi dưới độc lập, $r_{1} r_{2}$ nhân tổng.
8. Một giá trị 0.6 nghĩa là 60 phần trăm số trao đổi chéo kép mà độc lập tiên đoán thì có xuất hiện, nên sự nhiễu đã loại bỏ 40 phần trăm của chúng.
9. Vì một thể tái tổ hợp cần một số lẻ trao đổi chéo giữa các gene, và trên các khoảng cách lớn một số lẻ cùng một số chẵn trở nên bằng khả năng.
10. Một hàm bản đồ biến một tần số tái tổ hợp thành một khoảng cách bản đồ, hiệu chỉnh cho các trao đổi chéo bội bị giấu. Haldane giả thiết không có nhiễu và Kosambi cho phép nó; sự khác nhau quan trọng khi tần số tái tổ hợp lớn.
:::

## Bài tập

::: answer exr:g1-09-two-not-enough
Hai gene cho một khoảng cách, là một độ dài không có chiều thứ tự. Một gene thứ ba thêm một thứ tự, vì ba khoảng cách từng đôi chỉ có thể sắp trên một đường thẳng một cách, với hai cái ngắn cộng lại thành cái dài. Nó cũng cho bạn tìm sự nhiễu, điều mà hai gene không thể cho thấy.
:::

::: solution exr:g1-09-two-not-enough
Một tần số tái tổ hợp giữa hai gene nói chúng cách nhau bao xa nhưng không nói gì về cái gì nằm giữa chúng, và với chỉ hai gene thì không có cái "giữa". Một gene thứ ba cho ba khoảng cách từng đôi, và ba khoảng cách định ra một thứ tự duy nhất dọc theo đường thẳng: gene mà hai khoảng cách của nó cộng lại thành khoảng thứ ba nằm ở giữa. Trong một phép lai ba điểm thứ tự rơi thẳng ra từ các lớp hiếm nhất, và cùng các phép đếm cho cả hai khoảng cách khoảng lẫn sự nhiễu, không cái nào trong đó mà một phép lai hai gene có thể với tới.
:::

::: answer exr:g1-09-match
1 trao đổi chéo kép, 2 hàm bản đồ, 3 lớp bố mẹ, 4 hệ số trùng hợp, 5 sự nhiễu.
:::

::: solution exr:g1-09-match
Một trao đổi chéo kép là một giao tử được tạo với một trao đổi chéo ở cả hai khoảng cùng một lúc (1). Một hàm bản đồ là công thức biến một tần số tái tổ hợp thành một khoảng cách bản đồ (2). Các lớp bố mẹ là hai lớp phổ biến nhất, mang các tổ hợp khởi đầu của thể dị hợp ba (3). Hệ số trùng hợp là số trao đổi chéo kép quan sát trên số chờ đợi dưới độc lập (4). Sự nhiễu là xu hướng của một trao đổi chéo làm giảm cơ hội của một cái khác ở gần đó (5).
:::

::: answer exr:g1-09-find-order
1. Bố mẹ: $p\,q\,t$ và $+\,+\,+$. Trao đổi chéo kép: $p\,q$ và $t$. 2. Gene giữa là $t$. 3. Thứ tự là $p$, $t$, $q$.
:::

::: solution exr:g1-09-find-order
Hai lớp phổ biến nhất, $p\,q\,t$ và $+\,+\,+$, là các lớp bố mẹ, và hai lớp hiếm nhất, $p\,q$ và $t$, là các trao đổi chéo kép. So sánh một lớp bố mẹ với một lớp hiếm nhất: $p\,q\,t$ so với $p\,q$ chỉ khác ở $t$, kiểu dại trong trao đổi chéo kép và đột biến trong lớp bố mẹ. Gene mà một trao đổi chéo kép dời là gene giữa, nên $t$ nằm ở giữa và thứ tự là $p$, $t$, $q$.
:::

::: answer exr:g1-09-full
1. Thứ tự $p$, $t$, $q$. 2. $p$ đến $t$ là 10 đơn vị bản đồ và $t$ đến $q$ là 6 đơn vị bản đồ. 3. $c = 0.5$, sự nhiễu $0.5$.
:::

::: solution exr:g1-09-full
1. Các lớp bố mẹ là $p\,q\,t$ và $+\,+\,+$; các lớp hiếm nhất là $p\,q$ và $t$. Trao đổi chéo kép $p\,q$ chỉ khác lớp bố mẹ $p\,q\,t$ ở $t$, nên $t$ là gene giữa và thứ tự là $p$, $t$, $q$.
2. Khoảng I, giữa $p$ và $t$, chứa các trao đổi chéo đơn $p$ (97) và $q\,t$ (97) cùng cả hai trao đổi chéo kép (3 và 3): $r_{1} = (97 + 97 + 3 + 3)/2000 = 200/2000 = 0.10$, nên 10 đơn vị bản đồ. Khoảng II, giữa $t$ và $q$, chứa $p\,t$ (57) và $q$ (57) cùng hai kép: $r_{2} = (57 + 57 + 3 + 3)/2000 = 120/2000 = 0.06$, nên 6 đơn vị bản đồ.
3. Độc lập tiên đoán $0.10 \times 0.06 \times 2000 = 12$ trao đổi chéo kép. Số quan sát là $3 + 3 = 6$, nên $c = 6/12 = 0.5$ và sự nhiễu là $1 - 0.5 = 0.5$.
:::

::: answer exr:g1-09-recombinant-classes
1. $p$, $q\,t$, $p\,q$, $t$. 2. $p\,t$, $q$, $p\,q$, $t$. 3. $p$, $q\,t$, $p\,t$, $q$. Các kép tái tổ hợp trong mỗi khoảng đơn nhưng không cho cặp ngoài, vì một trao đổi chéo ở cả hai khoảng đưa $p$ và $q$ trở lại cách ghép đôi bố mẹ.
:::

::: solution exr:g1-09-recombinant-classes
1. Tái tổ hợp ngang qua $p$ đến $t$ là những đời con có giao tử trao đổi chéo ở khoảng I: các trao đổi chéo đơn $p$ và $q\,t$, cùng cả hai trao đổi chéo kép $p\,q$ và $t$.
2. Tái tổ hợp ngang qua $t$ đến $q$ là những cái có một trao đổi chéo ở khoảng II: các trao đổi chéo đơn $p\,t$ và $q$, và lại cả hai kép.
3. Cặp ngoài $p$ và $q$ tái tổ hợp ở bất cứ chỗ nào $p$ và $q$ đã tách ra, tức là bốn lớp trao đổi chéo đơn $p$, $q\,t$, $p\,t$ và $q$. Các kép $p\,q$ và $t$ không nằm trong số đó: một trao đổi chéo ở khoảng I và một cái khác ở khoảng II đổi chỗ gene giữa ra rồi vào, để $p$ và $q$ ở cách ghép đôi bố mẹ, nên các kép tính cho mỗi khoảng nhưng không cho cặp ngoài.
:::

::: answer exr:g1-09-outer-gap
1. $r_{pq} = 308/2000 = 0.154$. 2. Tổng khoảng là 0.16; phép đếm trực tiếp nhỏ hơn vì nó bỏ sót các trao đổi chéo kép. 3. $r_{1} + r_{2} - 2c\,r_{1}r_{2} = 0.10 + 0.06 - 2(0.5)(0.10)(0.06) = 0.154$.
:::

::: solution exr:g1-09-outer-gap
1. Cặp ngoài $p$ và $q$ tái tổ hợp trong bốn lớp trao đổi chéo đơn: $(97 + 97 + 57 + 57)/2000 = 308/2000 = 0.154$.
2. Hai khoảng cộng lại thành $0.10 + 0.06 = 0.16$, lớn hơn con số trực tiếp 0.154. Phép đếm trực tiếp bỏ ra sáu trao đổi chéo kép, vốn là bố mẹ đối với cặp ngoài dù tái tổ hợp ở mỗi khoảng.
3. Với $r_{1} = 0.10$, $r_{2} = 0.06$ và $c = 0.5$, công thức cho $0.10 + 0.06 - 2(0.5)(0.10)(0.06) = 0.16 - 0.006 = 0.154$, khớp với phép đếm trực tiếp. Số hạng $2c\,r_{1}r_{2} = 0.006$ là các trao đổi chéo kép, trừ đi một lần cho mỗi khoảng chúng đã được tính vào.
:::

::: answer exr:g1-09-map-functions-calc
1. 30 đơn vị bản đồ. 2. Haldane: 45.8 đơn vị bản đồ. 3. Kosambi: 34.7 đơn vị bản đồ; Kosambi là con số để tin trên khoảng cách này.
:::

::: solution exr:g1-09-map-functions-calc
1. Đọc thô, $r = 0.30$ là 30 đơn vị bản đồ.
2. Haldane: $d = -\tfrac{1}{2}\ln(1 - 0.60) = -\tfrac{1}{2}\ln(0.40) = -\tfrac{1}{2}(-0.916) = 0.458$ morgan, hay 45.8 đơn vị bản đồ.
3. Kosambi: $d = \tfrac{1}{4}\ln(1.60/0.40) = \tfrac{1}{4}\ln(4) = \tfrac{1}{4}(1.386) = 0.347$ morgan, hay 34.7 đơn vị bản đồ. Ở khoảng cách này con số thô 30 là một phép đếm thiếu, vì các trao đổi chéo bội giấu trong nó. Haldane hiệu chỉnh quá đà vì bỏ qua sự nhiễu, nên Kosambi, ở khoảng 35 đơn vị bản đồ, là con số để tin nơi các trao đổi chéo thật có nhiễu.
:::

::: answer exr:g1-09-which-trust
1. Cặp 0.05: $r$ và $d$ gần bằng nhau ở đó, nên một hàm bản đồ hầu như không thay đổi con số. 2. Kosambi, vì nó tính đến sự nhiễu mạnh. 3. Dùng một hàm bản đồ khi tần số tái tổ hợp lớn, cỡ trên 0.15; với các tần số nhỏ hãy để nguyên nó.
:::

::: solution exr:g1-09-which-trust
1. Ở $r = 0.05$ các gene gần, ít trao đổi chéo bội giấu trong phép đếm, và $r$ cùng $d$ gần như như nhau. Một hàm bản đồ dịch con số đi một chút xíu, nên việc áp dụng một cái hầu như không quan trọng.
2. Ở $r = 0.35$ các trao đổi chéo bội là thường. Vì sự nhiễu mạnh ở đây, Kosambi, vốn cài sự nhiễu vào, cho khoảng cách gần sự thật hơn; Haldane, vốn giả thiết không có, đặt các gene quá xa.
3. Một hàm bản đồ đáng dùng chỉ khi tần số tái tổ hợp đủ lớn để các trao đổi chéo bị giấu cắn, cỡ trên 0.15. Dưới mức đó, hãy dựng từ tần số thô; trên mức đó, hãy hiệu chỉnh, và ưu tiên Kosambi nơi sự nhiễu được biết là mạnh.
:::

::: hint exr:g1-09-derive-outer
Tần số tái tổ hợp của một khoảng đếm cả các trao đổi chéo đơn lẫn các trao đổi chéo kép của nó. Cặp ngoài chỉ đếm các trao đổi chéo đơn. Hãy viết các phần trao đổi chéo đơn là $r_{1}$ và $r_{2}$ mỗi cái trừ đi các kép, rồi cộng.
:::

::: answer exr:g1-09-derive-outer
Thể tái tổ hợp của khoảng I là các trao đổi chéo đơn cộng các kép của nó, nên phần trao đổi chéo đơn là $r_{1} - f_{\mathrm{d}}$; tương tự $r_{2} - f_{\mathrm{d}}$ cho khoảng II. Cặp ngoài chỉ tái tổ hợp cho các cái đơn, nên $r_{ab} = (r_{1} - f_{\mathrm{d}}) + (r_{2} - f_{\mathrm{d}}) = r_{1} + r_{2} - 2f_{\mathrm{d}}$. Với $f_{\mathrm{d}} = c\,r_{1}r_{2}$, điều này là $r_{ab} = r_{1} + r_{2} - 2c\,r_{1}r_{2}$, và $2c\,r_{1}r_{2}$ là các trao đổi chéo kép, bỏ đi một lần cho mỗi khoảng.
:::

::: solution exr:g1-09-derive-outer
1. Phần tái tổ hợp ngang qua khoảng I là các trao đổi chéo đơn của nó cùng với các trao đổi chéo kép, nên nó bằng $r_{1}$, và phần trao đổi chéo đơn tự nó là $r_{1} - f_{\mathrm{d}}$. Theo cùng cách phần trao đổi chéo đơn của khoảng II là $r_{2} - f_{\mathrm{d}}$.
2. Cặp ngoài $a$ và $b$ tái tổ hợp cho một trao đổi chéo đơn ở một trong hai khoảng, nhưng một trao đổi chéo kép để $a$ và $b$ ở cách ghép đôi bố mẹ. Nên $r_{ab}$ chỉ đếm các cái đơn: $r_{ab} = (r_{1} - f_{\mathrm{d}}) + (r_{2} - f_{\mathrm{d}}) = r_{1} + r_{2} - 2f_{\mathrm{d}}$.
3. Đưa $f_{\mathrm{d}} = c\,r_{1}r_{2}$ vào kết quả đó để được $r_{ab} = r_{1} + r_{2} - 2c\,r_{1}r_{2}$. Số hạng $2c\,r_{1}r_{2}$ là hai lần phần trao đổi chéo kép: mỗi trao đổi chéo kép được tính một lần trong $r_{1}$ và một lần trong $r_{2}$, nên nó bị trừ hai lần khi khoảng cách ngoài được đọc trực tiếp.
:::

::: hint exr:g1-09-half-ceiling
Hãy nghĩ các trao đổi chéo giữa hai gene như một phép đếm có thể là 0, 1, 2, 3 và cứ thế. Chỉ một phép đếm lẻ cho một thể tái tổ hợp. Cho phần cuối, dùng $e^{-x} \approx 1 - x$ với $x$ nhỏ và $e^{-x} \to 0$ với $x$ lớn.
:::

::: answer exr:g1-09-half-ceiling
1. Một trao đổi chéo đổi chỗ hai đầu và cho một thể tái tổ hợp; một cái thứ hai đổi chúng về bố mẹ; một cái thứ ba cho một thể tái tổ hợp lần nữa, nên chỉ một số lẻ trao đổi chéo tạo một thể tái tổ hợp. 2. Khi các gene đi xa nhau phép đếm trao đổi chéo lớn lên, và một tổng lẻ cùng một tổng chẵn trở nên bằng khả năng, mỗi cái khoảng một nửa, nên $r \to 0.5$. 3. Trong $r = \tfrac{1}{2}(1 - e^{-2d})$, khi $d \to \infty$ số hạng $e^{-2d} \to 0$ nên $r \to 0.5$; với $d$ nhỏ, $e^{-2d} \approx 1 - 2d$ nên $r \approx d$. Nghịch đảo, $d = -\tfrac{1}{2}\ln(1 - 2r)$.
:::

::: solution exr:g1-09-half-ceiling
1. Một giao tử là bố mẹ đối với hai gene trừ khi mẩu giữa chúng bị đổi chỗ một số lẻ lần. Một trao đổi chéo đổi chỗ hai đầu, cho một thể tái tổ hợp; một trao đổi chéo thứ hai đổi chúng về, cho một thể bố mẹ; một cái thứ ba cho một thể tái tổ hợp lần nữa. Nên một phép đếm lẻ trao đổi chéo tạo một thể tái tổ hợp và một phép đếm chẵn tạo một thể bố mẹ.
2. Các gene càng xa nhau, càng nhiều trao đổi chéo rơi vào giữa chúng, và với một phép đếm lớn thì cơ hội của một tổng lẻ cùng cơ hội của một tổng chẵn mỗi cái tiến đến một nửa. Phần tái tổ hợp là cơ hội của một tổng lẻ, nên nó tiến đến 0.5 và leo không cao hơn.
3. Trong dạng Haldane $r = \tfrac{1}{2}(1 - e^{-2d})$, khi $d$ lớn lên $e^{-2d}$ rơi về không và $r$ tăng lên $\tfrac{1}{2}$. Với $d$ nhỏ, $e^{-2d} \approx 1 - 2d$, nên $r \approx \tfrac{1}{2}(2d) = d$, đường thẳng gần gốc. Để nghịch đảo, viết $2r = 1 - e^{-2d}$, nên $e^{-2d} = 1 - 2r$, và lấy logarit cho $-2d = \ln(1 - 2r)$, tức là $d = -\tfrac{1}{2}\ln(1 - 2r)$.
:::

::: hint exr:g1-09-design
Thể dị hợp ba phải mang cả ba đột biến trên một nhiễm sắc thể và các allele kiểu dại trên cái kia, và thể kiểm phải đồng hợp về cả ba đột biến. Các lớp bố mẹ sẽ là phổ biến nhất, các trao đổi chéo kép hiếm nhất, dù thứ tự hoá ra là gì.
:::

::: answer exr:g1-09-design
Lai một thể dị hợp ba, mang cả ba đột biến trên một nhiễm sắc thể và các allele kiểu dại trên nhiễm sắc thể bạn của nó, với một thể kiểm lặn ba lần. Đếm tám lớp trong đời con; hai lớp phổ biến nhất là các lớp bố mẹ và hai lớp hiếm nhất là các trao đổi chéo kép. So sánh một lớp trao đổi chéo kép với một lớp bố mẹ để tìm gene giữa, đọc mỗi khoảng cách khoảng từ phần tái tổ hợp của nó với các kép được tính vào cả hai, và lấy sự nhiễu từ các kép so với số chờ đợi. Nuôi đủ đời con, hàng nghìn, để các lớp trao đổi chéo kép hiếm không bị bỏ sót.
:::

::: solution exr:g1-09-design
1. Trước hết dựng một thể dị hợp ba mang ba đột biến $1$, $2$ và $3$ cùng nhau trên một nhiễm sắc thể và ba allele kiểu dại trên nhiễm sắc thể tương đồng. Lai nó với một thể kiểm đồng hợp lặn về cả ba. Thể kiểm chỉ truyền allele lặn, nên kiểu hình của mỗi đời con đọc ra giao tử nó nhận từ thể dị hợp ba.
2. Đếm tất cả đời con và phân chúng vào tám lớp kiểu hình. Bạn không cần thứ tự trước: hai lớp phổ biến nhất luôn là các lớp bố mẹ, và hai lớp hiếm nhất luôn là các trao đổi chéo kép, vì một kép cần hai trao đổi chéo trong một lần giảm phân.
3. Đặt một lớp trao đổi chéo kép cạnh một lớp bố mẹ; gene duy nhất khác nhau là gene ở giữa, định ra thứ tự. Đọc mỗi khoảng cách khoảng như phần tái tổ hợp của nó, tính các trao đổi chéo kép vào cả hai khoảng. Tìm hệ số trùng hợp như số kép quan sát trên $r_{1} r_{2}$ nhân tổng, và sự nhiễu như $1 - c$. Vì các lớp trao đổi chéo kép có thể dưới một phần trăm nhiều, hãy nuôi đời con hàng nghìn để các lớp ấy được thấy và đếm.
:::
