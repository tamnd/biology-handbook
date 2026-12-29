---
title: Bài tập
source: content/M2-metabolism/07-the-respiratory-chain/exercises.md
source_hash: "17b5254d"
translator: agent:m2-ch07
reviewed_by: ""
---

Một sao là một bài ngắn, ba sao là một dự án nhỏ.

::: exercise exr:m2-07-who-am-i {level=1 kind=context}
Hãy gọi tên cỗ máy hay chất mang.

1. Tôi nhận từng electron một từ phức hệ III, và tôi sống trong nước bên cạnh màng.
2. Tôi nằm trong màng, và tôi cũng là một enzyme của chu trình Krebs.
3. Tôi làm ra ATP, và tôi chưa từng giữ một electron nào.
4. Chỉ mình tôi gặp oxygen.
5. Tôi mang hai electron và hai proton đi qua lớp dầu.
:::

::: exercise exr:m2-07-worth-of-acetyl {level=1 kind=computation}
Một nhóm acetyl đi một vòng chu trình Krebs. Nó nạp đầy 3 NADH và 1 FADH₂, và làm ra 1 GTP.

1. Chuỗi chuyển ra bao nhiêu proton nhờ nó?
2. Đó là bao nhiêu ATP, nếu mỗi ATP cần 4 proton, và là bao nhiêu khi cộng thêm GTP?
3. Một vòng không dùng trực tiếp oxygen nào. Chuỗi dùng bao nhiêu phân tử O₂ cho các chất mang của nó?
:::

::: exercise exr:m2-07-another-chain {level=1 kind=data}
Một vi khuẩn có chuỗi gồm bốn chất mang P, Q, R và S. Ba chất độc cắt nó ở ba chỗ. Chất mang đầy được ghi F, chất mang rỗng được ghi E.

| Chỗ cắt | P | Q | R | S |
| --- | --- | --- | --- | --- |
| X | E | E | F | E |
| Y | F | E | F | F |
| Z | E | E | F | F |

1. Viết ra thứ tự của bốn chất mang, từ thức ăn tới oxygen.
2. Mỗi chất độc cắt ở đâu?
3. Một chất độc thứ tư để cả bốn chất mang đều rỗng. Nó cắt ở đâu?
:::

::: exercise exr:m2-07-breathing-nitrate {level=1 kind=computation}
Một số vi khuẩn trong đất sống không cần oxygen và trao electron cho nitrate. Cặp nitrate và nitrite có thế +0,42 V ở pH 7 [@nelson2021].

1. Từ NADH, ở −0,32 V, xuống tới nitrate là bao nhiêu vôn?
2. Một mol NADH cho bao nhiêu năng lượng, với hai electron? Một vôn đáng giá 193 kilôjun trên một mol khi có hai electron.
3. So sánh với 220 kilôjun của oxygen. Vì sao nhiều vi khuẩn trong số này dùng oxygen trước khi có cả hai?
:::

::: exercise exr:m2-07-atp-for-each-oxygen {level=1 kind=computation}
Một glucose dùng 6 O₂ và cho 32 ATP, trong đó 28 đến từ chuỗi.

1. Đó là bao nhiêu nguyên tử oxygen?
2. Ứng với một nguyên tử là bao nhiêu ATP của chuỗi?
3. Con số này nhỏ hơn 2,5. Những chất mang nào kéo nó xuống?
:::

::: exercise exr:m2-07-lactate-as-fuel {level=2 kind=computation}
Tim lấy lactate từ máu và đốt nó. Lactate thành pyruvate trong bào tương, và việc này nạp đầy 1 NADH. Rồi pyruvate được đốt trong chất nền.

1. Liệt kê mọi chất mang mà một lactate nạp đầy, và số ATP làm ra không cần chuỗi.
2. Đếm số ATP cho một lactate, một lần với mỗi con thoi.
3. Một glucose cho hai lactate và lãi 2 ATP. Hãy chứng tỏ rằng các con số của bạn cộng lại thành 32 và 30 của mệnh đề.
:::

::: exercise exr:m2-07-leaking-share {level=2 kind=derivation}
Một phần $\lambda$ của số proton được chuyển ra rò trở vào mà không qua ATP synthase. Lấy 112 proton cho mỗi glucose, 4 proton cho mỗi ATP, và 4 ATP làm ra không cần chuỗi.

1. Chứng tỏ rằng một glucose cho $Y(\lambda) = 32 - 28\lambda$ ATP.
2. $Y(0)$ và $Y(1)$ là bao nhiêu? Giá trị nào mô tả một chất tách cặp mạnh?
3. Ở tế bào gan lúc nghỉ, khoảng 1,3 ATP được làm ra cho mỗi nguyên tử oxygen [@brand1993]. Lấy 2,5 làm giá trị khi không có rò. Phần $\lambda$ nào sẽ giải thích được chênh lệch này nếu rò là nguyên nhân duy nhất?
4. Proton không rò theo một phần cố định. Vì sao phần rò lớn hơn khi tế bào làm ít ATP?
:::

::: exercise exr:m2-07-protons-with-errors {level=2 kind=data}
Trong ti thể gan chuột cống, chuỗi chuyển $8.3 \pm 1.0$ proton cho mỗi nguyên tử oxygen với một nhiên liệu nạp đầy NAD, và $6.0 \pm 0.2$ với succinate [@alshawi1981].

1. Đổi cả hai giá trị cùng độ bất định của chúng ra ATP cho mỗi nguyên tử oxygen, với 4 proton cho mỗi ATP.
2. So sánh với các trung bình đo được trong bài thực hành, 2,47 và 1,55.
3. 8,3 nằm dưới 10 bao nhiêu lần độ bất định của chính nó? Đó có phải là mâu thuẫn không?
4. Hiệu của hai con số là phần của phức hệ I. Bạn được bao nhiêu, và nó bất định tới mức nào? (Độ bất định của một hiệu cộng với nhau theo bình phương.)
:::

::: exercise exr:m2-07-milliseconds {level=2 kind=data}
Thời gian để một nửa số chất mang trở nên rỗng, sau một mũi oxygen, là 2 ms với cytochrome *c*₅₄₉, 8 ms với *b*₅₅₇ và 500 ms với *b*₅₅₃ [@storey1969]. Giả sử mỗi chất rỗng đi theo một tỉ lệ cố định trong mỗi khoảng thời gian.

1. Sau 8 ms, bao nhiêu phần của mỗi chất vẫn còn đầy?
2. Tính hằng số tốc độ $k = 0.693/t_{1/2}$ của mỗi chất, theo đơn vị 1/s.
3. Trong một chuỗi đang làm việc, mỗi cytochrome được nạp đầy rồi làm rỗng khoảng 50 lần mỗi giây. Chất nào trong ba chất không thể nằm trên đường chính?
:::

::: exercise exr:m2-07-size-of-the-ring {level=2 kind=derivation}
Giả sử một synthase cần $c$ proton cho ba ATP, và việc giao nhận tốn thêm một proton cho mỗi ATP.

1. Chứng tỏ rằng một glucose với 112 proton cho $Y = 4 + 336/(c+3)$ ATP.
2. Tính $Y$ với $c = 8$, 9, 10 và 15.
3. Với $c$ nào thì bạn được 32 của sách giáo khoa?
4. Một vòng lớn có thể có ích ở đâu, dù nó cho ít ATP hơn? Hãy nghĩ tới một kho proton chỉ đầy hơn chất nền một chút.
:::

::: exercise exr:m2-07-water-that-you-make {level=2 kind=estimation}
Một người nghỉ ngơi toả nhiệt 100 oát, và mỗi mol oxygen ứng với khoảng 470 kilôjun.

1. Người này dùng bao nhiêu mol O₂ trong một ngày?
2. Phức hệ IV làm ra từ đó bao nhiêu nước, tính bằng gam?
3. So sánh với lượng nước uống trong một ngày. Một số động vật sa mạc hầu như không uống. Điều gì có thể giúp chúng?
:::

::: exercise exr:m2-07-oxygen-is-short {level=3 kind=derivation}
Một tế bào có ít oxygen và nhiều nhiên liệu. Nhiên liệu nào cho nhiều ATP hơn với mỗi O₂: glucose hay palmitic acid?

Dùng 2,5 và 1,5 ATP, và lối vào cao cho glucose. Một palmitic acid cho 8 acetyl-CoA, 7 NADH và 7 FADH₂, và tốn 2 ATP lúc đầu. Mỗi acetyl-CoA đáng giá 10 ATP. Rồi hãy tìm một quy tắc chung: số ATP cho mỗi O₂ phụ thuộc thế nào vào tỉ số giữa FADH₂ và NADH?
:::

::: exercise exr:m2-07-an-unknown-poison {level=3 kind=context}
Một chất mới làm giảm ATP của tế bào. Bạn có ti thể, một điện cực đo oxygen, một máy đo ánh sáng cho cytochrome, một chất tách cặp đã biết, nhiên liệu nạp đầy NADH, succinate và ADP. Chất ấy có thể (a) chặn phức hệ I, (b) chặn phức hệ IV, (c) chặn ATP synthase, hoặc (d) là một chất tách cặp. Hãy lên kế hoạch cho dãy phép đo ngắn nhất phân biệt được bốn khả năng này. Viết ra điều bạn chờ đợi ở mỗi khả năng.
:::

::: exercise exr:m2-07-honest-interval {level=3 kind=estimation}
"Một glucose cho 30 tới 32 ATP." Hãy lập một khoảng trung thực. Cho số proton cho mỗi ATP nằm giữa 11/3 và 4, phần rò nằm giữa 0 và 0,26, và con thoi là một trong hai loại. Tìm giá trị thấp nhất và cao nhất. Rồi cho một bảng tính bốc ngẫu nhiên mỗi đầu vào một nghìn lần, và vẽ biểu đồ tần số. Đầu vào nào làm nó rộng ra nhiều nhất? Bạn sẽ in gì trong một cuốn sách giáo khoa?
:::

::: exercise exr:m2-07-more-papers {level=3 kind=data}
Bảng của bài thực hành có năm bài báo. Hãy tìm thêm ba bài đã đo tỉ số P/O của ti thể, trước năm 1975 nếu có thể. Ghi lại loài vật, cơ quan, nhiên liệu, tỉ số, độ bất định và phương pháp. Thêm chúng vào hình vẽ. Các giá trị cũ có nằm gần số nguyên hơn không? Hãy đưa ra hai cách giải thích, một từ hoá học và một từ con người.
:::
