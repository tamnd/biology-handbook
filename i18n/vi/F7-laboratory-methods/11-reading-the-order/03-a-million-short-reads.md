---
title: Một triệu đoạn đọc ngắn
source: content/F7-laboratory-methods/11-reading-the-order/03-a-million-short-reads.md
source_hash: "58e32e4e"
translator: agent:f7-ch11
reviewed_by: ""
---

Trong một cái máy có một tấm kính, không lớn hơn một bàn tay. Một ngọn đèn bật lên trong chốc lát, và tấm kính phủ đầy những điểm màu li ti, như một thành phố ban đêm nhìn từ máy bay. Máy ảnh chụp một bức. Một chất lỏng chảy qua mặt kính, và đèn lại bật. Các điểm vẫn đứng ở chỗ cũ. Nhưng nhiều điểm nay có màu khác.

Mỗi điểm là một mảnh DNA đang được đọc, một trong hàng triệu mảnh. Bước đi đến đây là bỏ bản gel. Việc đọc nay diễn ra *trong khi* chuỗi dài ra, từng chữ một, và không có gì phải xếp theo độ dài. @fig:f7-11-rounds cho thấy bằng cách nào.

## Một chỗ dừng có thể gỡ bỏ

::: mechanism mech:f7-11-rounds (Một chữ, một bức ảnh)
1. *Một mảnh.* Một mạch đơn DNA được buộc một đầu vào mặt kính.
2. *Một cụm.* Mảnh ấy được chép tại chỗ, hết lần này đến lần khác, cho đến khi một vùng nhỏ đầy những mạch giống nhau. Một mạch cho quá ít ánh sáng để máy ảnh thấy, còn cả vùng thì đủ.
3. *Thêm và nhìn.* Cả bốn chữ cùng đi vào, mỗi chữ có màu riêng và mỗi chữ có một chốt dừng. Enzyme đặt một chữ lên mỗi mạch và không làm gì thêm được nữa. Một bức ảnh cho thấy màu của từng cụm.
4. *Gỡ.* Chất màu và chốt dừng được lấy đi. Mạch có lại cái móc của nó, và vòng tiếp theo có thể bắt đầu.

::: figure fig:f7-11-rounds {fig=f7-11-rounds width=1 alt="Bốn phần trên một tấm kính. 1: một mạch xanh đứng trên mặt kính. 2: nhiều mạch xanh giống nhau đứng sát nhau. 3: bên cạnh mỗi mạch đã mọc một mạch cam ngắn, và ở đầu nó có một chấm màu và một thanh đen. 4: các chấm và các thanh đã mất. Bên dưới, năm bức ảnh tròn của cùng ba đốm. Đọc từ trái sang phải, đốm thứ nhất cho T G A C T, đốm thứ hai C A G T A, đốm thứ ba G G T C A."}
:::
:::

Chữ dừng của Sanger kết thúc một chuỗi mãi mãi. Chữ này chỉ kết thúc nó trong một vòng. Thứ mà máy ảnh thu được là một chồng ảnh. Hãy chọn một đốm và đi xuyên qua cả chồng, và bạn có một đoạn đọc.

::: definition def:f7-11-short-read (Giải trình tự đoạn đọc ngắn) {lean="none: a term of laboratory practice"}
**Giải trình tự đoạn đọc ngắn** đọc hàng triệu mảnh DNA ngắn cạnh nhau. Mỗi mảnh thành một cụm bản sao giống nhau, mọi bản sao dài thêm một chữ trong mỗi vòng, và một bức ảnh sau mỗi vòng cho biết đó là chữ nào.
:::

David Bentley và cộng sự mô tả phương pháp này năm 2008 [@bentley2008]. Các cụm của họ rộng khoảng một micromet, và các đoạn đọc của họ ngắn, 35 chữ. Nhưng số đoạn đọc nhiều đến mức mỗi chỗ trong hệ gene được đọc trung bình hơn 30 lần.

*Cái gì được đo?* Màu của một đốm trong mỗi bức ảnh. *Cái gì được giả định?* Rằng mọi mạch của đốm đều giống nhau, và rằng tất cả đã dài thêm cùng một số chữ.

## Lệch nhịp

Chính ở giả định thứ hai mà mọi thứ bắt đầu hỏng. Hãy nghĩ đến một nghìn người đi hàng ngang theo nhịp trống. Ở mỗi nhịp có một hai người lỡ một bước, và một hai người bước hai bước. Sau mười nhịp bạn thấy một hàng người. Sau một trăm nhịp bạn thấy một đám đông.

Trong một cụm, một mạch lỡ một vòng khi không có chữ nào đến được với nó, và nó chạy trước khi một chữ không có chốt dừng lọt vào. Năm 2009, Martin Kircher và cộng sự tìm ra các tỉ lệ: trong mỗi vòng có khoảng 0,5 phần trăm số mạch tụt lại, và khoảng 0,4 phần trăm chạy trước [@kircher2009]. Với bộ hoá chất đời trước, các tỉ lệ là 0,8 và 0,6 phần trăm.

::: example ex:f7-11-in-step (Còn bao nhiêu mạch đúng nhịp?)
Phần bị lệch nhịp trong một vòng là $0.005 + 0.004 = 0.009$. Vậy trong mỗi vòng 0,991 số mạch giữ được nhịp. Sau 36 vòng, phần còn đúng nhịp là
$$ 0.991^{36} = 0.722 $$
và sau 100 vòng là
$$ 0.991^{100} = 0.405 $$
Vậy ở chữ 100, hơn một nửa số mạch cho ánh sáng của một chữ bên cạnh.
:::

Màu của đốm trở thành một hỗn hợp. Máy tính trừ bớt ánh sáng của các chữ bên cạnh bằng phép tính, nếu không thì chẳng đoạn đọc nào có được 151 chữ. Nhưng phần nghi ngờ còn lại lớn dần về cuối.

@fig:f7-11-out-of-step (b) cho thấy điều đó ở các đoạn đọc nấm men của phần mở đầu. Chúng tôi đặt 184 544 đoạn dọc theo hệ gene đã biết của nấm men này và đếm những chữ không khớp. Ở vòng 20, cứ 1 000 chữ có 0,5 chữ sai. Ở vòng 149 là 2,1, gấp khoảng bốn lần. Vậy các chữ cuối là các chữ kém hơn, và đám đông có lẽ là nguyên nhân. Một nghiên cứu khác thấy cùng sự tăng ấy và đưa ra cùng lí do [@schirmer2015].

::: figure fig:f7-11-out-of-step {fig=f7-11-out-of-step width=1 alt="(a) Hai đường đi xuống cho phần bản sao còn đúng nhịp, tính bằng phần trăm, theo vòng. Bộ hoá chất cũ hơn xuống 24 ở vòng 100, bộ mới hơn xuống 40. (b) Số chữ sai trên 1 000 theo vòng, ở các đoạn đọc nấm men. Đường này đi từ 8 ở vòng 1 xuống khoảng 0,5 ở vòng 20, rồi lên chậm đến 2 ở vòng 149. Ở vòng 83 có một điểm đứng cao hẳn, ở mức 11."}
Lệch nhịp. (a) Phần mạch còn đúng nhịp, tính từ các tỉ lệ năm 2009. (b) Số chữ sai trong mỗi 1 000 chữ, theo từng vòng, đếm trong các đoạn đọc đầu tiên của tệp nấm men. Vòng 1 cũng tệ, và cách đếm của chúng tôi không cho biết vì sao.
:::

## Một bức ảnh hỏng

Trong hình có một điểm không khớp. Ở vòng 83, cứ 1 000 chữ có 11 chữ sai, gấp mười lần vòng 82 hay 84. Không đám đông nào làm thế, vì một đám đông không tự bước đều trở lại.

::: example ex:f7-11-bad-field (Lỗi vòng 83 là tại ai?)
Máy ảnh chụp tấm kính từng ô một, và phần đầu của tệp đến từ 19 ô. Ở vòng 83, ô 1208 có 1 857 chữ sai trong 8 591 chữ. Đó là $1857/8591 = 0.216$, hơn một chữ trong năm. Các ô khác có $2031 - 1857 = 174$ chữ sai trong $180131 - 8591 = 171540$ chữ, và
$$ 174/171540 = 0.00101 $$
như ở các vòng trước và sau. Ở vòng 82 và 84, ô 1208 có 9 và 16 chữ sai. Vậy một bức ảnh đã hỏng, của một ô trong một vòng. Tệp không nói vì đâu.
:::

Ở đây máy không viết chữ N nào. Nó viết ra các chữ, và nhiều chữ sai. Thứ làm lộ bức ảnh hỏng là một *trình tự đã biết* để so. Đó là đối chứng dương của phương pháp này.

Giờ bạn cũng giải được câu đố của phần mở đầu. Tên của sáu hàng có chữ N ở chữ 123 mang theo chỗ của chúng trên tấm kính: chúng nằm cạnh nhau ở rìa của một bức ảnh. Ở vòng 123, cái rìa này bị mất. Một lỗi của DNA thì đi theo DNA. Lỗi này đi theo *chỗ đứng và vòng đọc*.

Còn một loại chữ sai nữa thuộc về đây. Có những mảnh ngắn hơn đoạn đọc. Khi mảnh đã hết, không còn ánh sáng nào đến, và một cái máy dùng hai màu đọc "không có ánh sáng" là G. Khi ấy đoạn đọc kết thúc bằng một hàng dài chữ G mà không nấm men nào có [@chen2018c].

::: check chk:f7-11-half-step
Một bộ hoá chất mới giảm cả hai tỉ lệ của Kircher đi một nửa: 0,25 phần trăm tụt lại và 0,2 phần trăm chạy trước. Sau 100 vòng phần nào còn đúng nhịp? Sau bao nhiêu vòng thì nó tệ bằng bộ cũ sau 100 vòng?
:::

::: check chk:f7-11-mixed-cluster
Hai mảnh DNA khác nhau rơi xuống sát nhau đến mức chúng mọc thành một đốm. Máy ảnh thấy gì ở mỗi vòng? Làm sao một chương trình nhận ra điều đó trong 25 vòng đầu và bỏ đốm ấy đi?
:::
