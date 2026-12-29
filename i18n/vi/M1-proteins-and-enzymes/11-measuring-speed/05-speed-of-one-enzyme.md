---
title: Tốc độ của một enzyme
source: content/M1-proteins-and-enzymes/11-measuring-speed/05-speed-of-one-enzyme.md
source_hash: "64bdfecf"
translator: agent:m1-ch11
reviewed_by: ""
---

Trong một lá rau chân vịt, một enzyme tên là rubisco lấy carbon dioxide từ không khí. Khi có đủ carbon dioxide để dùng, một trung tâm hoạt động cố định khoảng ba phân tử trong một giây ở \qty{25}{°C} [@flamholz2019]. Trong một suối nước nóng có một vi khuẩn mang một enzyme tên là carbonic anhydrase. Nó ghép carbon dioxide với nước. Một phân tử của nó làm xong 4,4 triệu vòng trong một giây [@deluca2015].

Cả hai con số đều tính cho một enzyme và một giây. Muốn so sánh chúng, bạn không cần biết trong bình có bao nhiêu enzyme. Nhưng để *có được* chúng, phải có người biết điều đó.

## Đếm số vòng

::: definition def:m1-11-turnover-number (Hằng số xúc tác) {lean="none: a ratio of two measured quantities"}
**Hằng số xúc tác** $k_\mathrm{cat}$ là số phân tử cơ chất lớn nhất mà một trung tâm hoạt động biến thành sản phẩm trong một đơn vị thời gian. Nó bằng tốc độ cực đại chia cho nồng độ các trung tâm hoạt động, $k_\mathrm{cat} = V_\mathrm{max}/E_0$, và đơn vị của nó là một trên giây.
:::

Trong bức tranh của ta với một phức chất, $k_\mathrm{cat}$ chính là $k_2$. Khi một enzyme có nhiều bước hơn, $k_\mathrm{cat}$ là kết quả chung của tất cả, và bước chậm nhất có trọng lượng lớn nhất. Một chia cho $k_\mathrm{cat}$ là thời gian cho một vòng của một enzyme đang bận.

::: example ex:m1-11-one-round-time (Một vòng của một invertase)
Một invertase của vi khuẩn *Bacillus* có hằng số xúc tác 746 mỗi giây ở \qty{30}{°C}, và $K_\mathrm{M}$ = \qty{62.9}{mmol/L} với sucrose [@zhou2016].

*Một enzyme đang bận.* Một vòng mất $1/746 = 0.00134$ giây, hơn một phần nghìn một chút.
:::

Michaelis và Menten không thể cho một hằng số xúc tác. Họ có một dịch chiết, và không ai nói được nó chứa bao nhiêu phân tử enzyme. Với một con số ngày nay, ta có thể đoán.

::: estimate est:m1-11-enzyme-in-the-flask (Trong bình có bao nhiêu enzyme?)
Trong thí nghiệm thứ nhất, tốc độ cực đại là 0,0391 độ mỗi phút. Với 55 độ cho một mol mỗi lít, đó là $0.0391/55 = 0.00071$ mol mỗi lít trong một phút, hay $0.00071/60 = 1.2 \times 10^{-5}$ trong một giây.

Giả sử invertase nấm men của họ quay vòng nhanh cỡ invertase vi khuẩn ở trên, 746 lần trong một giây. Khi đó lượng enzyme là $1.2 \times 10^{-5}/746 = 1.6 \times 10^{-8}$ mol mỗi lít.

Dung dịch đường loãng nhất của thí nghiệm ấy có $5.2 \times 10^{-3}$ mol mỗi lít. Vậy có hơn 300 000 phân tử đường cho mỗi phân tử enzyme.

Con số đi mượn có thể sai mười lần. Kết luận vẫn đứng vững: cơ chất nhiều hơn enzyme rất nhiều, như định luật đòi hỏi.
:::

## Khi cơ chất hiếm

Hằng số xúc tác mô tả một enzyme đã đầy. Nhiều enzyme trong tế bào thì không đầy. Khi đó điều gì là quan trọng?

Hãy lấy định luật và cho $[\text{S}]$ nhỏ so với $K_\mathrm{M}$. Ở mẫu số, $K_\mathrm{M} + [\text{S}]$ khi ấy gần bằng $K_\mathrm{M}$. Với $V_\mathrm{max} = k_\mathrm{cat}E_0$, bạn được

$$ v = \frac{k_\mathrm{cat}}{K_\mathrm{M}}\,E_0\,[\text{S}] \qquad \text{for little substrate.} $$ {#eq:m1-11-scarce}

Công thức này đúng khi có ít cơ chất. Đây là một định luật tốc độ bậc hai, như của hai phân tử gặp nhau rồi phản ứng. Tỉ số đứng trước là hằng số tốc độ của nó.

::: definition def:m1-11-catalytic-efficiency (Hiệu suất xúc tác) {lean="none: a ratio of two measured quantities"}
**Hiệu suất xúc tác** của một enzyme với một cơ chất là $k_\mathrm{cat}/K_\mathrm{M}$. Nó là hằng số tốc độ của quá trình từ enzyme tự do và cơ chất hiếm thành enzyme tự do và sản phẩm, tính bằng lít mỗi mol trong một giây.
:::

Với invertase của *Bacillus*, nó là $746/0.0629 = 11900$ lít mỗi mol trong một giây. Con số ấy nằm dưới mức giữa của các enzyme. Từ cơ sở dữ liệu BRENDA, Arren Bar-Even và cộng sự lấy ra vài nghìn hằng số. Trung vị của $k_\mathrm{cat}$ là khoảng 10 mỗi giây, của $K_\mathrm{M}$ khoảng \qty{0.1}{mmol/L}, và của hiệu suất khoảng $10^{5}$ [@bareven2011]. Enzyme trong sách giáo khoa, với một triệu vòng trong một giây, là loại hiếm (@fig:m1-11-turnover-scale).

::: figure fig:m1-11-turnover-scale {fig=m1-11-turnover-scale width=1 alt="Một thang hằng số xúc tác từ 0,01 đến 10 triệu mỗi giây, mỗi bước gấp mười bước trước. Enzyme cắt giới hạn nằm giữa 0,01 và 0,1, rubisco rau chân vịt ở 3, trung vị của 1 942 giá trị ở 10, một invertase vi khuẩn ở 746, và một carbonic anhydrase ở 4,4 triệu. Thời gian cho một vòng ghi bên cạnh mỗi dấu."}
Hằng số xúc tác của vài enzyme, trên một thang mà mỗi bước là một thừa số mười. Vòng tròn rỗng là trung vị của 1 942 giá trị. Các thời gian là cho một vòng của một enzyme đang bận. Chúng được đo ở những nhiệt độ khác nhau, nên hãy đọc luỹ thừa của mười. Dữ liệu từ nhiều bài báo [@bareven2011; @milo2015; @flamholz2019; @zhou2016; @deluca2015].
:::

## Giới hạn của nước

Hiệu suất có thể cao tuỳ ý không? Không. Một enzyme không thể dùng một cơ chất trước khi gặp nó, và chúng gặp nhau nhờ [[diffusion>|khuếch tán]]. Hai phân tử cỡ này gặp nhau trong nước với hằng số tốc độ khoảng $10^{9}$ lít mỗi mol trong một giây [@milo2015]. Đó là cái trần. Một số enzyme tới gần nó.

Ở gần một con số trên giấy chưa chứng tỏ rằng khuếch tán quyết định nhịp. Có một phép thử tốt hơn: làm cho nước đặc hơn. Nếu enzyme phải chờ cơ chất đến, nó phải chậm lại đúng bằng số lần mà khuếch tán chậm lại.

::: evidence ev:m1-11-thick-water (Enzyme này có chờ cơ chất của nó không?)
*Câu hỏi.* Triosephosphate isomerase biến một đường phosphate nhỏ thành một đường phosphate khác, một bước trong việc sử dụng glucose. Nó bị giới hạn bởi hoá học của chính nó, hay bởi việc cơ chất đi tới?

*Phương pháp.* Stephen Blacklow và cộng sự đo $k_\mathrm{cat}/K_\mathrm{M}$ trong nước có ngày càng nhiều sucrose hoặc glycerol. Những chất này làm dung dịch đặc hơn đối với các phân tử nhỏ [@blacklow1988].

*Đối chứng.* Họ làm như thế với một enzyme đột biến có $k_\mathrm{cat}$ nhỏ hơn khoảng một nghìn lần. Hoá học của nó chậm, nên việc cơ chất đến nhanh hay chậm phải không ảnh hưởng tới nó. Trong đối chứng thứ hai, họ dùng những polymer dài. Chúng làm một chất lỏng đặc đối với cái thìa, nhưng để các phân tử nhỏ tự do đi giữa các sợi.

*Kết quả.* Với enzyme bình thường, sau khi chia cho enzyme đột biến, hiệu suất giảm đều theo độ đặc: đặc gấp đôi, hiệu suất còn một nửa. Các polymer không có tác dụng gì.

*Loại trừ.* Ý cho rằng hoá học trên enzyme quyết định nhịp khi cơ chất hiếm. Một thay đổi trong hoá học không thể đi theo độ đặc một đối một mà lại bỏ qua các polymer.

*Còn bỏ ngỏ.* Phép thử không phân biệt được lúc cơ chất đến với lúc sản phẩm rời đi, vì cả hai đi qua cùng một thứ nước.
:::

Một trung tâm hoạt động tốt hơn sẽ không làm enzyme này nhanh hơn khi cơ chất thấp. Nước là giới hạn.

## Điều mà hiệu suất không nói

Tỉ số này thường được dùng để xếp hạng enzyme. Hãy cẩn thận. Hai enzyme có cùng hiệu suất có thể khác nhau một trăm lần về tốc độ, nếu một enzyme có $k_\mathrm{cat}$ cao và $K_\mathrm{M}$ cao và cơ chất dồi dào. Với một enzyme gặp *hai cơ chất cùng lúc*, tỉ số này là con số đúng. Nó cho biết cơ chất nào được dùng nhanh hơn khi nồng độ bằng nhau. Để xếp hạng những enzyme khác nhau, nó là một người chỉ đường tồi [@eisenthal2007].

::: check chk:m1-11-kcat
Một enzyme bịa ra có $V_\mathrm{max}$ là \qty{30}{µmol/L} trong một giây, với \qty{0.05}{µmol/L} trung tâm hoạt động. Hằng số xúc tác của nó là bao nhiêu, và một vòng mất bao lâu?
:::
