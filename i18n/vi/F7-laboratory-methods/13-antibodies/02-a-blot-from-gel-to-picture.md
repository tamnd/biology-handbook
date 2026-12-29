---
title: Bản thấm, từ gel đến bức hình
source: content/F7-laboratory-methods/13-antibodies/02-a-blot-from-gel-to-picture.md
source_hash: "48bbf8d4"
translator: agent:f7-ch13
reviewed_by: ""
---

Hãy nghĩ đến một lớp thạch có một đồng xu ở giữa. Bạn thấy đồng xu, nhưng không chạm được vào nó. Bản gel giữ protein theo kiểu ấy. Chúng đã được xếp theo kích thước, như Chương 7, Điện di trên gel, giải thích, và chúng nằm đó, ở bên trong. Kháng thể là một phân tử lớn. Nó sẽ cần nhiều ngày để len vào, và nhiều ngày nữa để được rửa ra.

Năm 1979, Harry Towbin, Theophil Staehelin và Julian Gordon lấy các protein ra ngoài. Họ đặt một tờ màng mỏng lên bản gel và dùng điện trường kéo các protein sang. Mọi vạch đến tờ màng theo đúng thứ tự cũ, giờ nằm trên bề mặt, nơi một bàn tay với tới được [@towbin1979]. Đó là lí do của cả phương pháp: *tờ màng thì chạm vào được, còn bản gel thì không*.

::: definition def:f7-13-western-blot (Thấm protein) {lean="none: a term of laboratory practice"}
Trong phép **thấm protein (western blot)**, các protein của một mẫu được xếp theo kích thước trong một bản gel, được đưa sang một tờ màng, và được một kháng thể làm cho hiện ra ở đó.
:::

## Từng bước, kèm lí do

@fig:f7-13-blot-strip theo một protein trên đường đi của nó. Các số trong danh sách là số của các ô.

::: mechanism mech:f7-13-from-gel-to-light (Từ gel đến ánh sáng)
1. Trong [[gel-electrophoresis|bản gel]], các chuỗi đã duỗi ra và phủ xà phòng, và chuỗi nhỏ chạy trước.
2. Một điện trường kéo chúng sang ngang, lên một tờ màng giữ lại mọi protein.
3. Những chỗ còn trống của tờ màng được phủ bằng một protein vô hại, ví dụ protein của sữa. Nếu để trống, tờ màng sẽ bắt cả các kháng thể, vì chúng cũng là protein.
4. Kháng thể thứ nhất được cho vào. Nó ở lại nơi nó tìm thấy mảng của mình, và phần còn lại bị rửa trôi.
5. Kháng thể thứ hai bám vào chân của kháng thể thứ nhất. Nó mang một enzyme.
6. Enzyme làm ra ánh sáng, hay một màu, từ một chất trong dịch. Máy ảnh thấy một vạch.

::: figure fig:f7-13-blot-strip {fig=f7-13-blot-strip width=1 alt="Sáu ô nhỏ. 1: một bản gel có các vạch. 2: các mũi tên kéo các vạch lên một tờ màng. 3: protein sữa lấp những chỗ trống của tờ màng. 4: một kháng thể thứ nhất ngồi trên X. 5: hai kháng thể thứ hai mang enzyme ngồi trên kháng thể thứ nhất. 6: các enzyme cho ánh sáng và máy ảnh thấy một vạch."}
Từ gel đến ánh sáng. X màu xanh, mọi protein khác màu xám, và enzyme màu cam. Các phân tử không được vẽ đúng tỉ lệ.
:::
:::

Mỗi bước có lỗi riêng. Nếu kéo quá yếu, các protein lớn ở lại trong gel. Nếu kéo quá lâu, các protein nhỏ chạy xuyên qua màng và mất đi. Nếu phủ kém, cả tờ màng xám lại. Và nếu rửa quá ngắn, chỗ nào cũng sáng.

## Vì sao cần hai kháng thể?

Sao không gắn enzyme vào kháng thể thứ nhất và bớt đi một bước? Có hai lí do.

::: example ex:f7-13-two-layers (Lớp thứ hai mua được gì)
*Ví dụ với số liệu tự đặt.* Bốn kháng thể thứ hai tìm được chỗ trên chân và lưng của một kháng thể thứ nhất, và mỗi kháng thể mang 2 enzyme. Vậy một phân tử X nhận $4 \times 2 = 8$ enzyme thay vì 2, và vạch sáng gấp bốn.
:::

Lí do thứ hai là chuyện thực tế. Một phòng thí nghiệm có thể có năm mươi kháng thể thứ nhất từ thỏ. Một lọ kháng thể thứ hai, được làm ra để chống kháng thể thỏ, phục vụ tất cả. Vậy chỉ phải gắn enzyme vào một loại phân tử.

::: definition def:f7-13-secondary-antibody (Kháng thể thứ hai) {lean="none: a term of laboratory practice"}
**Kháng thể thứ hai** là kháng thể bám vào các kháng thể khác, ví dụ mọi kháng thể từ thỏ. Nó mang enzyme hay chất màu.
:::

Việc này có giá của nó. Lớp thứ hai nhân lên mọi lỗi của lớp thứ nhất. Một kháng thể thứ nhất ngồi nhầm protein cũng nhận được bốn trợ thủ của mình.

## Ví dụ xuyên suốt

Giờ đến tuyên bố của ta: ở nấm men bánh mì, protein X tăng lên khi tế bào chuyển từ 25 °C sang 37 °C. @fig:f7-13-cut-blot cho thấy bản thấm với lọ B. Phần (a) là cả tờ màng. Bốn làn chứa tế bào mát và ấm của chủng bình thường, rồi tế bào mát và ấm của chủng không có gene của X.

::: figure fig:f7-13-cut-blot {fig=f7-13-cut-blot width=1 alt="Phần a, cả tờ màng: một thang và bốn làn. Vạch của X ở 102 yếu ở tế bào bình thường mát, mạnh ở tế bào bình thường ấm, và không có ở chủng mất gene. Một vạch ở 60 có trong cả bốn làn. Pgk1 đều nhau. Phần b: hai dải hẹp cắt ra từ đó, X ở 102 và Pgk1. Vạch ở 60 đã mất."}
Một bản thấm, cho xem hai lần, ví dụ với số liệu tự đặt. (a) Cả tờ màng với lọ B. (b) Cũng tờ màng ấy, cắt thành hai dải. Trong (b) không có gì sai, vậy mà vẫn thiếu một thứ.
:::

::: example ex:f7-13-read-the-sheet (Đọc cả tờ màng)
*Ví dụ với số liệu tự đặt,* theo đơn vị ánh sáng:

| Vạch | bình thường, 25 °C | bình thường, 37 °C | mất gene, 25 °C | mất gene, 37 °C |
| --- | --- | --- | --- | --- |
| 102 kDa | 100 | 300 | 0 | 1 |
| 60 kDa | 200 | 200 | 200 | 200 |
| Pgk1 | 100 | 102 | 98 | 101 |

*Trước hết* là vạch ở 102 kDa. Nó ở đúng độ cao, và nó mất khi gene mất. Vậy nó là X. Chia cho Pgk1, nó tăng $(300/102)/(100/100) = 2.94$ lần, khớp với mức tăng gấp ba của ba cặp mẻ cấy ở Chương 2.

*Rồi* đến vạch ở 60 kDa. Nó ở lại khi gene đã mất. Vậy nó không thể được làm ra từ gene này, dù nguyên vẹn hay từng mảnh. Lọ B bám vào một protein thứ hai.
:::

Tuyên bố về X đứng vững. Trên bản thấm, lọ B dùng được, vì bản gel đã tách hai protein ra, và bạn đọc ở 102 kDa. Điều người đọc phải biết là cái lọ này thấy hai thứ.

## Cái mà chiếc kéo lấy đi

Phần (b) cho thấy một bản thấm như thế thường trông ra sao khi in. Hai dải hẹp, gọn và đậm, X ở trên và Pgk1 ở dưới. Vạch ở 60 kDa đã mất, và lời cảnh báo mất theo. Người chỉ thấy phần (b) sẽ mua lọ B và dùng nó để nhuộm, nơi không có bản gel nào xếp protein. Ở đó protein thứ hai sẽ bị tưởng là X.

Đó không nhất thiết là ý xấu, vì tạp chí có ít chỗ. Nhiều tạp chí in cả tờ màng trong một tệp kèm bài báo. Hãy tìm nó.

*Cái gì được đo?* Ánh sáng ở một độ cao của tờ màng. *Cái gì được giả định?* Rằng X chạy đến độ cao này, rằng nó đã sang được tờ màng, rằng không có thứ nào khác mang một mảng tương tự nằm ở đó, và rằng protein gấp đôi thì ánh sáng gấp đôi. *Nó hỏng ra sao?* Một protein sai, một protein bị mất, một tờ màng xám, một vạch quá sáng không tăng thêm được. *Người đọc nên đòi xem gì?* Cả tờ màng cùng thang của nó, làn mất gene, đối chứng nạp mẫu, và số mẻ cấy.

::: check chk:f7-13-no-milk
Có người quên phủ những chỗ trống của tờ màng. Bức hình sẽ trông ra sao? Dải chỉ có kháng thể thứ hai có cho thấy lỗi này không?
:::

::: check chk:f7-13-piece-of-x
Trong một bản thấm khác, một vạch ở 60 kDa biến mất ở chủng không có gene, cùng với vạch ở 102 kDa. Giờ nó có thể là gì? Kháng thể này tốt hơn hay kém hơn lọ B?
:::
