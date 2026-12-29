---
title: Ba con vật, ba chất thải
source: content/M2-metabolism/13-nitrogen-in-and-out/01-three-animals-three-wastes.md
source_hash: "e3bd8c33"
translator: agent:m2-ch13
reviewed_by: ""
---

Hãy cạo vệt trắng khỏi tảng đá và nhìn các hạt dưới một kính hiển vi tốt. Bạn thấy những quả cầu nhỏ, phần lớn rộng từ nửa micromet đến năm micromet [@casotti2004]. Chúng gồm uric acid, chủ yếu ở dạng muối, và một ít protein. Phần sẫm màu của bãi phân đến từ ruột. Phần trắng là nước tiểu của con chim.

Vậy chim cũng có nước tiểu, và nó trông như bột nhão. Nước tiểu của chó gần như toàn là nước. Cá vàng có một ít nước tiểu, nhưng phần lớn nitrogen thải của nó hoàn toàn không đi lối ấy.

## Homer Smith đóng một cái hộp

Làm sao người ta biết con cá thải nitrogen ra ở chỗ nào? Năm 1929 Homer Smith quấn một vách cao su mỏng quanh giữa thân một con cá rồi đặt nó vào một cái hộp có hai ngăn. Đầu và mang nằm ở ngăn trước, còn phần đuôi nằm ở ngăn sau. Rồi Smith đo nitrogen trong nước ở cả hai bên [@smith1929].

Ngăn trước thắng xa. Ở một con cá vàng nặng 235 gam, mang thải ra 26 miligam nitrogen trong một ngày, còn nước tiểu chứa chưa đến năm miligam. Gần như tất cả những gì ra khỏi mang là ammonia. Ở cá chép, mang thải ra lượng nitrogen gấp sáu đến mười lần thận. Con cá thở chất thải của nó vào ao.

Ba phân tử mang phần lớn nitrogen thải của động vật. Đây là chúng, đặt cạnh nhau.

::: compare cmp:m2-13-three-wastes (Ba cách gói nitrogen)
| | ammonia | urea | uric acid |
| --- | --- | --- | --- |
| công thức | NH₃, trong cơ thể chủ yếu là NH₄⁺ | CH₄N₂O | C₅H₄N₄O₃ |
| số nguyên tử nitrogen | 1 | 2 | 4 |
| phần nitrogen trong khối lượng | 82 phần trăm | 47 phần trăm | 33 phần trăm |
| trong nước | tan dễ | tan dễ | hầu như không tan |
| với cơ thể | có hại dù chỉ một lượng nhỏ | vô hại ở lượng lớn hơn nhiều | một chất rắn nằm ngoài máu |
| ai dùng nó nhiều nhất | cá xương, nòng nọc | thú, cóc trưởng thành, cá mập và cá đuối | chim, thằn lằn và rắn |
:::

Hàng cuối theo các bài tổng quan cũ [@baldwin1948]. Ít con vật nào chỉ dùng một trong ba chất. Bạn làm ra một ít uric acid và một ít ammonia bên cạnh urea. Câu hỏi luôn là chất nào mang *phần nhiều nhất*.

## Nơi sống có liên quan gì

Hãy nhìn hàng cuối của bảng. Bạn có thấy một quy tắc không? Cá sống trong nước, và chim sống trong không khí. Nhưng cá chép và cá phổi đều là cá, và một trong hai loài đôi khi sống trong bùn khô. Hãy thử quy tắc ấy với những con số thật.

:::: lab lab:m2-13-waste-and-water (Nơi sống có quyết định chất thải không?) {kind=data data=nitrogen-waste minutes=45}
*Câu hỏi.* Mười loài động vật có xương sống sống ở những nơi từ vùng nước mở tới đất khô. Phần ammonia, urea và uric acid đi theo nơi sống, hay đi theo họ hàng?

*Dự đoán của bạn.* Hãy xếp thứ tự, con có phần ammonia lớn nhất đứng đầu: cá chép, cóc trưởng thành, nòng nọc, gà mái, rùa cạn ở đất khô, rùa ao, người. Hãy viết thứ tự ấy ra.

*Các bước.*

1. *Với bút chì.* Hãy vẽ ba cột trên giấy kẻ ô: nước, nơi ẩm hoặc thay đổi, đất khô. Ghi mỗi hàng của bảng thành một thanh dài mười ô, với một kiểu tô cho ammonia, một kiểu cho urea và một kiểu cho uric acid. Để trắng phần còn lại.
2. *Với máy tính.* Hãy mở tệp `nitrogen-waste.csv` và sắp nó theo `place` rồi theo `ammonia`. Tính phần ammonia trung bình cho mỗi nơi.
3. Hãy so hai loài ếch cóc với nhau, rồi so ba loài rùa. Chúng là họ hàng gần. Giữa chúng có gì thay đổi?
4. Hãy so thứ tự của bạn với dự đoán.

| Con vật | Nơi sống | Ammonia | Urea | Uric acid |
| --- | --- | --- | --- | --- |
| cá vàng, *Carassius auratus* | nước | 79 | 13 | |
| cá chép, *Cyprinus carpio* | nước | 60 | 6 | 0,2 |
| cá phổi cẩm thạch, *Protopterus aethiopicus* | nước | 50 | | |
| cũng loài ấy, đang ngủ | bùn khô | 0 | 100 | |
| ếch có vuốt châu Phi, *Xenopus laevis* | nước | 81 | 19 | |
| cóc thường, *Bufo bufo*, nòng nọc | nước | 80 | 20 | |
| cũng loài ấy, trưởng thành | đất ẩm | 15 | 85 | |
| rùa ao châu Âu, *Emys orbicularis* | nước và đất | 14 | 47 | 2,5 |
| rùa cạn rừng châu Phi, *Kinixys erosa* | đất ẩm | 6 | 61 | 4,2 |
| rùa cạn Hy Lạp, *Testudo graeca* | đất khô | 4 | 22 | 52 |
| gà mái, *Gallus gallus* | đất khô | 17 | 10 | 63 |
| người, *Homo sapiens* | đất khô | 4 | 88 | 0,8 |

*Cách đọc.* Các con số là phần trăm của nitrogen thải [@smith1929] [@smith1930] [@munro1953] [@moyle1949] [@davis1927] [@folin1905]. Với ếch, cóc và cá phổi đang ngủ, người ta chỉ đếm ammonia và urea, nên hai số cộng lại thành 100. Ô trống nghĩa là bài báo không cho con số nào. Khi một hàng không đủ 100, các chất khác giữ phần còn lại.

*Điều gì có thể sai.* Các bài báo trải trên năm mươi năm và dùng nhiều phương pháp. Đứng sau mỗi hàng chỉ có ít con vật. Ba trong mười loài đã ăn ít hoặc không ăn gì trước khi thử, và thức ăn làm các con số thay đổi. Và mười loài do chúng tôi chọn không phải là một mẫu công bằng của mọi động vật có xương sống.
::::

Trong nước, phần ammonia trung bình là 70 phần trăm, và trên đất khô là khoảng 9. Con cóc đổi cách khi nó rời ao, còn ếch có vuốt ở trong nước suốt đời thì không đổi. Trong các loài rùa, uric acid tăng lên khi đất khô hơn. Điều đó trả lời câu hỏi thứ nhất trong phần dự đoán của bạn, và nó trông như một quy tắc: *càng ít nước, càng ít ammonia.*

Nhưng quy tắc ấy không nói hết. Bạn và con rùa cạn cùng sống trên đất khô, và bạn hầu như không làm ra uric acid. Vậy nơi sống đặt ra giới hạn, và trong giới hạn ấy họ hàng là điều có trọng lượng. Một loài thú phải làm việc với những enzyme của tổ tiên nó.

::: check chk:m2-13-rule-and-limits
Một con sa giông sống trong ao khi còn là ấu trùng, và về sau sống trên cạn phần lớn thời gian trong năm. Bạn đoán phần ammonia của nó ở hai giai đoạn ra sao? Phép đo nào sẽ cho thấy rằng sự thay đổi đi cùng cơ thể chứ không đi cùng nước xung quanh?
:::

::: check chk:m2-13-grams-of-waste
Một con cá vàng thải ra 12 miligam nitrogen trong một ngày, và 80 phần trăm của lượng ấy là ammonia. Như vậy là bao nhiêu miligam ammonia, NH₃? Hãy dùng phần nitrogen trong bảng.
:::

Vì sao nước lại có liên quan? Muốn thấy điều đó, bạn phải biết nitrogen đến từ đâu, và vì sao ammonia không thể chờ.
