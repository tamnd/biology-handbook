---
title: Gene truyền khi chạm nhau
source: content/B1-microbiology/09-genes-of-microbes/05-genes-passed-by-touch.md
source_hash: "2a858cdd"
translator: agent:b1-ch09
reviewed_by: ""
---

Năm 1946, Joshua Lederberg là một sinh viên y khoa, khoảng 20 tuổi. Ông đến gặp Edward Tatum ở Yale với một câu hỏi: vi khuẩn có gì giống như giới tính không [@lederberg1946]? Phần lớn các nhà sinh học nghĩ là không. Nếu hai chủng có thể trộn gene với nhau, người ta phải bắt được sự pha trộn ấy, dù nó chỉ hình thành một lần giữa hàng triệu tế bào.

## Một phép lai bắt được một phần mười triệu

Mẹo ở đây là để mọi tế bào khác chết đói. *E. coli* K-12 tự làm ra mọi amino acid và vitamin từ đường và muối khoáng. Tatum có những thể đột biến đã mất vài khả năng trong số đó. Hãy lấy một chủng mất hai khả năng và một chủng khác mất hai khả năng khác. Không chủng nào mọc được trên một đĩa chỉ có đường và muối khoáng. Một tế bào có đủ cả bốn khả năng thì mọc được, và nó làm ra một khuẩn lạc.

::: evidence ev:b1-09-cross-of-two-strains (Hai cái mất đối lại hai cái mất)
*Câu hỏi.* Hai chủng *E. coli* K-12 có thể cho ra những tế bào mang tính trạng của cả hai không?

*Phương pháp.* Chủng một cần biotin và methionine. Chủng hai cần threonine và proline. Hai chủng được trộn với nhau và trải lên những đĩa không có chất nào trong bốn chất ấy [@tatum1947].

*Đối chứng.* Mỗi chủng được trải riêng. Sau đó người ta làm một hỗn hợp gồm một chủng và chỉ phần dịch nuôi của chủng kia, đã lọc để không còn tế bào nào trong đó.

*Kết quả.* Hỗn hợp cho khoảng 100 khuẩn lạc trên mỗi $10^9$ tế bào. Từng chủng riêng rẽ không cho khuẩn lạc nào, và dịch đã lọc cũng không. Các tế bào mới sinh ra con giống mình: các tế bào con của chúng có đủ cả bốn khả năng.

*Loại trừ.* Các khuẩn lạc không phải là hai chủng sống cạnh nhau và nuôi nhau, vì chúng sinh ra con giống mình. Chúng không do một chất trong dịch nuôi tạo ra. Khả năng chúng là những thể đột biến gặp may bị loại trừ bằng một phép đếm (@ex:b1-09-two-mutations-at-once).

*Còn bỏ ngỏ.* Gene đi qua một cây cầu, đi qua khi hai tế bào nhập làm một, hay nhờ một thứ chỉ tồn tại trong chốc lát trong nước?
:::

::: example ex:b1-09-two-mutations-at-once (Có thể là đột biến không?)
Một chủng mất một khả năng có thể lấy lại nó nhờ một đột biến mới. Tatum và Lederberg tìm thấy khoảng một tế bào như thế trong $10^7$.

*Hai đột biến cùng lúc.* Nếu hai thay đổi độc lập với nhau, xác suất của chúng nhân với nhau: $10^{-7} \times 10^{-7} = 10^{-14}$.

*Chờ đợi.* Trong $10^9$ tế bào, điều đó cho $10^9 \times 10^{-14} = 10^{-5}$ khuẩn lạc, tức một khuẩn lạc trong 100 000 thí nghiệm như thế.

*Nhìn thấy.* Khoảng 100 khuẩn lạc. Như vậy là gấp $100/10^{-5} = 10^7$ lần số khuẩn lạc do đột biến. Đó là lí do mỗi chủng mất *hai* khả năng. Nếu mỗi chủng mất một, $10^9 \times 10^{-7} = 100$ khuẩn lạc sẽ đến từ đột biến, nhiều bằng số đến từ phép lai, và không ai phân biệt được chúng.
:::

Câu hỏi còn bỏ ngỏ cuối cùng là câu mà Davis mang đến ống chữ U của ông. Ông đặt hai loại tế bào vào hai nhánh và cho dịch lỏng đi qua màng lọc. Không có tế bào mới nào xuất hiện, như hình (a) của @fig:b1-09-u-tube cho thấy. Không có màng lọc thì có. Vậy ở đây các tế bào phải chạm nhau [@davis1950]. Hãy giữ hình ảnh này: màng lọc *chặn* sự chuyển gene này và *không chặn* phage. (Chúng tôi biết công trình của Davis qua những lời kể về sau, vốn khớp với nhau, chứ không qua chính bài báo.)

## Cái vòng biết lan truyền

Sự chuyển gene này có chiều. Năm 1952, hai nhà Lederberg và Luca Cavalli thấy rằng một số chủng cho và những chủng khác chỉ nhận, và chính khả năng cho cũng được truyền sang khi tiếp xúc [@ledcavalli1952]. Tế bào nào nhận được nó thì trở thành tế bào cho.

Nguyên nhân là một vòng DNA thứ hai, nhỏ, nằm cạnh vòng tròn lớn. Một vòng như thế được gọi là *plasmid*, và nó được sao chép riêng. Vòng này là plasmid F, F là chữ đầu của "fertility", nghĩa là khả năng sinh sản, với 99 159 cặp base [@enafplasmid]. Một số gene của nó dựng nên một sợi mảnh, tức [[pilus>|lông pilus]], và những gene khác dựng nên cỗ máy trao DNA. Cả quá trình được gọi là [[bacterial-conjugation>|tiếp hợp]] (@fig:b1-09-conjugation-strip).

::: mechanism mech:b1-09-conjugation (Tiếp hợp trong bốn bước)
1. Một lông pilus của tế bào cho chạm vào một tế bào không có plasmid và dính vào nó.
2. Lông pilus ngắn lại, và hai tế bào nằm áp thành vào nhau. Trong tế bào cho, một enzyme cắt một trong hai mạch của plasmid ở một chỗ cố định.
3. Mạch bị cắt đi sang tế bào kia, đầu bị cắt đi trước. Mỗi tế bào làm ra mạch thứ hai còn thiếu từ mạch mà nó có.
4. Bây giờ cả hai tế bào có một plasmid nguyên vẹn. Tế bào cho không mất gì, và đến lượt mình tế bào nhận có thể cho.

::: figure fig:b1-09-conjugation-strip {fig=b1-09-conjugation-strip width=1 alt="Bốn hình, mỗi hình có hai tế bào hình que nằm cạnh nhau. Mỗi tế bào có một vòng DNA xanh. Hình a: tế bào bên trái còn có một vòng nhỏ gồm hai mạch đỏ, là plasmid F, và một sợi mảnh từ nó chạm vào tế bào bên phải. Hình b: hai tế bào nằm áp vào nhau, và một mạch của vòng nhỏ bị cắt. Hình c: mạch bị cắt chạy từ tế bào bên trái sang tế bào bên phải. Hình d: cả hai tế bào có một vòng gồm hai mạch đỏ, và cả hai có những sợi mảnh trên bề mặt."}
Plasmid F truyền từ một tế bào cho sang tế bào bên cạnh. Các hình đi cùng bốn bước [@virolle2020]. Plasmid được vẽ quá to: trong thực tế nó dài bằng một phần năm mươi vòng tròn lớn.
:::
:::

Phần lớn các lần truyền được thấy giữa những tế bào nằm sát nhau [@goldlust2023]. Trong nghiên cứu ấy, một tế bào có từ không đến năm lông pilus F, trung bình dài khoảng một micrômét. DNA cũng được thấy đi qua giữa những tế bào mà một lông pilus giữ ở cách nhau một quãng.

Plasmid mang những gene cho chính việc đi lại của nó, nên nó lan ra được ngay cả khi nó làm vật chủ tốn kém. Có những plasmid khác còn mang các gene giúp ích cho vật chủ, ví dụ để chống lại một kháng sinh. Chương 15 và Tập B7 kể điều này có nghĩa gì trong bệnh viện.

## Một bản đồ vẽ bằng đồng hồ

Thỉnh thoảng plasmid F được ghi vào vòng tròn lớn. Khi một tế bào như thế làm tế bào cho, nó trao phần đầu của F rồi, không ngừng, trao tiếp vòng tròn lớn nối phía sau. Cả vòng tròn sẽ mất khoảng 100 phút. Cặp tế bào gần như luôn rời nhau sớm hơn. Vì vậy các gene ở gần chỗ bắt đầu đến được nhiều tế bào, và các gene ở xa đến được ít tế bào.

Élie Wollman, François Jacob và William Hayes dùng điều này làm đồng hồ [@wollman1956]. Họ tách các cặp ra sau những khoảng thời gian khác nhau và hỏi những gene nào đã đến. Các gene đến theo một thứ tự cố định, gene này sau gene kia. Khoảng cách trên một phân tử đã trở thành số phút. Trong nhiều thập kỉ, bản đồ của *E. coli* được in thành một vòng tròn chia theo phút, và ở lần xuất bản cuối nó có 100 phút [@berlyn1998].

Rồi các chữ cái được đọc. Số phút và các chữ cái có khớp nhau không?

| Gene trong phép lai | Nó làm gì | Tên trong bản ghi | Vị trí (cặp base) |
| --- | --- | --- | --- |
| *azi* | làm tế bào nhạy với azide | *secA* | 108 279 |
| *ton* | cho phage T1 bám vào | *fhuA* | 167 484 |
| *lac* | dùng đường sữa | *lacZ* | 363 231 |
| *gal* | dùng galactose | *galK* | 788 831 |

Trong các phép lai, chúng đến theo thứ tự *azi*, *ton*, *lac*, *gal*. Bản ghi có đúng thứ tự ấy.

::: example ex:b1-09-minutes-and-letters (Từ phút đến chữ cái)
*Tốc độ.* Nếu 100 phút đưa sang 4 641 652 cặp base, một phút đưa sang $4641652/100 \approx 46400$, và một giây khoảng 770.

*Tiên đoán các khoảng cách.* Từ *azi* đến *ton* có $167484 - 108279 = 59205$ cặp base, tức $59205/46400 = 1.3$ phút. Từ *ton* đến *lac*: $195747/46400 = 4.2$ phút. Từ *lac* đến *gal*: $425600/46400 = 9.2$ phút.

*Riêng plasmid.* Với cùng tốc độ ấy, 99 159 cặp base của F cần $99159/46400 = 2.1$ phút.

*Điều được giả định.* Mạch đi sang với tốc độ đều, và mọi cặp bắt đầu cùng lúc. Cả hai chỉ gần đúng.
:::

Vậy hai phương pháp không có gì chung, một cái đồng hồ và một cái máy đọc, cho cùng một thứ tự gene.

::: check chk:b1-09-why-two-losses
Vì sao Tatum và Lederberg không dùng những chủng mà mỗi chủng chỉ mất một khả năng?
:::

::: check chk:b1-09-copy-not-move
Sau khi tiếp hợp, bao nhiêu tế bào có plasmid F nếu lúc đầu có một tế bào cho và một tế bào nhận? Điều này khác với việc đưa cho ai một đồng xu ở chỗ nào?
:::

::: check chk:b1-09-order-of-arrival
Một tế bào cho tưởng tượng trao các gene *k*, *m*, *p* theo thứ tự này. Các cặp bị tách ra vào lúc khoảng một nửa số tế bào đã nhận được *m*. Gene nào có trong nhiều tế bào hơn, *k* hay *p*, và vì sao?
:::
