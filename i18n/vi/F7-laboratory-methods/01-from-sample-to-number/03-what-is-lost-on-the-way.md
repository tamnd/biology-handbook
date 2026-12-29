---
title: Cái mất đi trên đường
source: content/F7-laboratory-methods/01-from-sample-to-number/03-what-is-lost-on-the-way.md
source_hash: "88375dc0"
translator: agent:f7-ch01
reviewed_by: ""
---

Hãy rót mật ong từ lọ này sang lọ khác. Một lớp mỏng ở lại trên thành thuỷ tinh. Rót tiếp sang lọ thứ ba, và lại một lớp nữa ở lại. Không ai làm đổ gì cả, vậy mà lọ thứ ba có ít hơn lọ thứ nhất. Protein cũng dính vào thành ống, vào màng lọc, vào hạt và vào cặn.

## Các mất mát nhân với nhau

Mỗi bước trao lại một phần của cái nó nhận được. Phần ấy có tên.

::: definition def:f7-01-recovery (Độ thu hồi của một bước) {lean="none: the name of a measured share"}
**Độ thu hồi của một bước** là lượng của một chất sau bước đó chia cho lượng trước bước đó. Nó là một số từ 0 đến 1, và thường được cho theo phần trăm.
:::

Bảng của một lần tinh sạch gọi chính tỉ lệ ấy là *hiệu suất* (@def:m1-03-protein-purification).

::: example ex:f7-01-three-steps (Ba bước tốt để lại một nửa)
Một mẫu có 100 đơn vị của một protein. Nó đi qua ba bước: tế bào được mở ra, cặn được li tâm xuống, và protein sang từ gel qua màng. Mỗi bước có độ thu hồi 0,80.

Sau bước thứ nhất còn $100 \times 0.80 = 80$ đơn vị. Bước thứ hai lấy đi 20 phần trăm của 80 đơn vị này, nên còn $80 \times 0.80 = 64$. Sau bước thứ ba là $64 \times 0.80 = 51.2$. Viết thành một dòng:
$$ 0.80 \times 0.80 \times 0.80 = 0.512. $$

Ba bước mỗi bước giữ 80 phần trăm thì để lại 51 phần trăm. *Chỗ hay trượt* là cộng các mất mát, 20 với 20 với 20, rồi nói còn 40 phần trăm. Nhưng mỗi bước chỉ có thể làm mất cái còn đến được với nó.
:::

Với mười bước như thế sẽ còn $0.80^{10} = 0.107$, khoảng một phần mười. Vì vậy một phương pháp tốt thường là một phương pháp ngắn.

## Mất đều nhau thì ít hại hơn

Một nửa số protein đã mất, và tấm áp phích trong hành lang không nói gì về chuyện ấy. Vậy đồ thị sai chăng? Không phải vì lí do này. Nó so sánh hai nhóm, và cả hai đều đã mất.

::: proposition prop:f7-01-equal-loss (Độ thu hồi bằng nhau biến mất khỏi tỉ số)
Cho hai mẫu chứa các lượng $a$ và $b$ của một chất, cả hai lớn hơn không. Cho mỗi mẫu đi qua cùng các bước, và ở mỗi bước hai mẫu có cùng độ thu hồi, lớn hơn không. Khi đó tỉ số của hai lượng ở cuối bằng tỉ số ở đầu, $b/a$.
:::

::: proof
Xét bước thứ nhất, với độ thu hồi $r$. Nó để lại $r\,a$ của mẫu thứ nhất và $r\,b$ của mẫu thứ hai. Tỉ số của chúng là $(r\,b)/(r\,a) = b/a$, vì cùng một thừa số đứng ở trên và ở dưới. Vậy bước thứ nhất không đổi tỉ số. Bước tiếp theo bắt đầu với hai lượng có đúng tỉ số này và cũng để nó nguyên như thế vì cùng lí do, và mỗi bước sau đó cũng vậy.
:::

::: example ex:f7-01-equal-and-unequal (Mất như nhau, và mất không như nhau)
*Ví dụ với số đặt ra.* Tế bào mát có 100 đơn vị X và tế bào ấm có 300. Tỉ số thật là 3,0.

*Bằng nhau.* Cả ba bước giữ lại 0,80 ở cả hai mẫu. Ở cuối còn $100 \times 0.512 = 51.2$ và $300 \times 0.512 = 153.6$ đơn vị. Tỉ số là $153.6/51.2 = 3.0$. Một nửa protein đã mất mà câu trả lời vẫn đúng.

*Không bằng nhau.* Thành của nấm men ấm dai hơn, nên bước thứ nhất chỉ giữ lại 0,60 protein của nó. Bây giờ mẫu ấm còn $300 \times 0.60 \times 0.80 \times 0.80 = 115.2$ đơn vị ở cuối, và tỉ số là
$$ 115.2/51.2 = 2.25. $$
Trong hai trường hợp nấm men vẫn là một. Chỉ việc mở tế bào là khác, và thông điệp đã co từ 3,0 xuống 2,25.

*Không bằng nhau, mà vốn chẳng khác gì nhau.* Cho cả hai loại tế bào cùng có 100 đơn vị, và cho độ thu hồi là 0,80 ở loại này và 0,40 ở loại kia. Khi ấy bạn thấy $80/40 = 2$. Một sự khác nhau hiện ra ở chỗ không có gì khác.
:::

@fig:f7-01-losses vẽ hai trường hợp đầu. Ở cặp cột cuối của mỗi hình, hãy xem cột này vào trong cột kia được mấy lần.

::: figure fig:f7-01-losses {fig=f7-01-losses width=1 alt="Các cặp cột lúc đầu và sau mỗi bước trong ba bước. Hình a: mẫu mát đi từ 100 xuống 80, 64 và 51, mẫu ấm từ 300 xuống 240, 192 và 154. Tỉ số giữ nguyên 3,0. Hình b: mẫu mát vẫn vậy, mẫu ấm đi từ 300 xuống 180, 144 và 115, và tỉ số giảm còn 2,25."}
Số đơn vị protein X lúc đầu và sau khi mở tế bào, li tâm và sang màng. (a) Hai mẫu mất cùng một tỉ lệ, và tỉ số giữ nguyên 3,0. (b) Tế bào ấm mở kém hơn, và tỉ số giảm còn 2,25. Ví dụ với số đặt ra.
:::

Đồ thị vẽ từ (b) trông gọn gàng không kém đồ thị vẽ từ (a). Cả ba bình ấm đều khó mở, nên chúng khớp với nhau, và các thanh không hề báo động.

## Mất một lượng cố định

Có những mất mát không phải là một tỉ lệ. Một thành nhựa có một số chỗ nhất định để protein dính vào, và khi đã đầy chỗ thì nó không lấy thêm nữa. Giả sử một cái ống luôn nuốt mất 20 đơn vị. Khi ấy mẫu mát còn $100 - 20 = 80$, mẫu ấm còn $300 - 20 = 280$, và tỉ số là $280/80 = 3.5$. Mẫu yếu chịu thiệt nhất.

Với một phần mười vật liệu, tức 10 và 30 đơn vị, thành ống lấy hết sạch của ống thứ nhất. Kết quả nói "tế bào mát không có protein", mà sự thật là có quá ít để sống sót qua cái ống. Vì thế các phòng thí nghiệm hay thêm thật nhiều một protein vô hại, chẳng hạn protein lòng trắng trứng, vào một dung dịch yếu. Nó lấp đầy các chỗ dính trước.

## Hai cách bắt được một mất mát

Làm sao biết được một độ thu hồi, khi bạn chỉ thấy đoạn cuối?

*Thêm một lượng đã biết.* Lúc đầu hãy thêm 50 đơn vị protein X tinh khiết vào một phần của mẫu, và để một phần khác y nguyên. Nếu ở cuối phần thứ nhất cho nhiều hơn 26 đơn vị thì $26/50 = 0.52$ của cái bạn thêm vào đã đi được đến nơi. Điểm yếu: protein thêm vào chưa bao giờ nằm sau một lớp thành, nên nó không nói gì về việc mở tế bào.

*Mang theo một bạn đường.* Pgk1 ở trong cùng những tế bào ấy và đi cùng một đường. Nếu một giọt quá nhỏ thì cả hai đều được ít hơn, và tỉ số giữ nguyên. Nhưng bạn đường chỉ giúp được với những mất mát đối xử với hai protein như nhau. Nếu việc sang từ gel qua màng khó hơn với các chuỗi dài thì X mất nhiều hơn Pgk1, và phép chia không sửa được điều đó.

Bản thân bạn đường cũng phải giữ nguyên. Giả sử tế bào ấm làm ra lượng Pgk1 gấp đôi tế bào mát. Khi ấy mỗi tỉ số ở 37 °C chỉ còn một nửa, và một mức tăng 3 lần trông như 1,5 lần.

Người đọc sẽ đòi xem gì? Phần cặn. Nhiệt có thể dồn X vào những cục vón chìm theo cặn, và khi ấy X giảm trong làn dù tế bào vẫn có nhiều như trước. Nếu làn của phần bỏ đi không có vạch X thì chuyện ấy đã không xảy ra.

::: check chk:f7-01-which-loss-hurts
Đây là hai mất mát trong phép so sánh nấm men mát với nấm men ấm. (a) Một phần tư của mỗi mẫu ở lại trong màng lọc. (b) Các mẫu mát phải chờ lâu hơn các mẫu ấm một giờ, và enzyme đã cắt mất một phần tư lượng X. Mất mát nào làm đổi tỉ số, và đổi theo chiều nào?
:::
