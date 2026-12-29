---
title: Có một hướng đi không?
source: content/E4-the-history-of-life/16-what-the-whole-record-says/06-is-there-a-direction.md
source_hash: "a6befba1"
translator: agent:e4-ch16
reviewed_by: ""
---

Ở đầu kho hoá thạch, mọi sự sống mà ta nhìn thấy đều nhỏ bé. Ở cuối kho có cá voi. Giữa hai đầu là hàng nghìn triệu năm. Đầu óc ta kẻ một đường từ đầu này đến đầu kia, rồi vẽ thêm một mũi tên trên đường ấy. Trong đá có mũi tên nào không?

Khoan trả lời. Trước hết hãy chơi một trò với mười sáu quân cờ.

## Mười sáu dòng và một bức tường

Đặt mười sáu quân cờ lên bậc 1 của một cầu thang. Một quân cờ là một dòng dõi, và bậc thang là kích thước cơ thể của nó. Dưới bậc 1 có một bức tường: không gì có thể nhỏ hơn. Trong mỗi vòng, một nửa số quân ở mỗi bậc đi lên một bậc và một nửa đi xuống một bậc. Quân nào phải xuống dưới bậc 1 thì ở lại đó. Chẳng ai ưa đỉnh thang, và lên hay xuống có xác suất như nhau.

| Vòng | Bậc 1 | Bậc 2 | Bậc 3 | Bậc 4 | Bậc 5 | Bậc trung bình |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 16 | | | | | 1,00 |
| 1 | 8 | 8 | | | | 1,50 |
| 2 | 8 | 4 | 4 | | | 1,75 |
| 3 | 6 | 6 | 2 | 2 | | 2,00 |
| 4 | câu trả lời của bạn | ? | ? | ? | ? | ? |

Hãy tính vòng 4 trước khi nhìn @fig:e4-16-wall. Bạn được 6, 4, 4, 1 và 1 quân, và trung bình là $35/16 = 2.19$.

::: figure fig:e4-16-wall {fig=e4-16-wall width=1 alt="Năm nhóm 16 quân cờ, mỗi nhóm là một vòng từ 0 đến 4, trên các bậc 1 đến 5, phía trên một bức tường gạch chéo. Vòng 0: cả 16 quân ở bậc 1. Vòng 1: 8 và 8. Vòng 2: 8, 4, 4. Vòng 3: 6, 6, 2, 2. Vòng 4: 6, 4, 4, 1, 1. Một vạch ngắn chỉ trung bình, nó leo từ 1 lên 2,19. Bậc thấp nhất lúc nào cũng có quân cờ."}
Mười sáu quân cờ bên một bức tường. Vạch ngắn trong mỗi vòng là trung bình. Nó leo lên dù không quân nào bị đẩy. Bậc thấp nhất không bao giờ trống.
:::

Trung bình tăng. Cái lớn nhất tăng nhanh hơn, từ bậc 1 lên bậc 5. Thế mà trong luật chơi không hề có lực đẩy nào. Các quân cờ xuất phát sát một bức tường, và chỉ có một phía để toả ra.

::: model mod:e4-16-wall (Toả ra từ một bức tường) {lean="none: a game with simple rules, worked out by hand"}
*Giả định.* Mỗi dòng bắt đầu ở kích thước nhỏ nhất có thể. Trong mỗi vòng, nó to lên hoặc nhỏ đi một bậc, với xác suất như nhau. Dòng ở sát tường không thể nhỏ đi và ở lại đó. Không dòng nào kết thúc, và không dòng nào tách đôi.

*Kết quả.* Trung bình và cái lớn nhất tăng, còn cái nhỏ nhất ở lại bên tường.

*Khi nào nó sai.* Các dòng thật có tách đôi và có kết thúc, với nhịp khác nhau ở các nhóm khác nhau. Những nhịp ấy có thể kéo trung bình lên hoặc xuống mà không dòng nào thay đổi bên trong.
:::

Daniel McShea đặt tên cho hai trường hợp. Trong một xu hướng *bị đẩy*, mỗi dòng có một lực đẩy, và cả đám đông dời đi. Trong một xu hướng *thụ động*, đám đông toả ra, và chỉ có không gian là không đều [@mcshea1994]. Phân biệt chúng bằng cách nào? Hãy nhìn cái *nhỏ nhất*. Nếu tất cả bị đẩy lên thì cái nhỏ nhất cũng tăng. Nếu đám đông chỉ toả ra thì cái nhỏ nhất ở nguyên chỗ cũ.

## Sự sống có một bức tường

Bây giờ hãy nhìn thế giới đang sống. Những cơ thể nhỏ nhất và đơn giản nhất có một tế bào không có nhân. Chúng có biến đi khi những cơ thể lớn hơn đến không? Hãy cân chúng. Trong lượng carbon của mọi sinh vật, vi khuẩn giữ khoảng 70 tỉ tấn, còn mọi động vật cộng lại khoảng 2 [@baron2018]. Bậc thấp nhất vẫn đầy như xưa. Vậy sự lớn lên của cơ thể lớn nhất, tính trên cả lịch sử sự sống, phần lớn trông giống sự toả ra từ một bức tường. Phía dưới không còn mấy chỗ.

Nhưng một bức tường không nhất thiết giải thích được mọi thứ. Với động vật ở biển, đã có người đi đo.

::: evidence ev:e4-16-body-size (Những động vật lớn hơn ở biển)
*Câu hỏi.* Trong 542 triệu năm, động vật biển có lớn lên không, và những bước ngẫu nhiên có giải thích được điều đó không?

*Phương pháp.* Noel Heim và cộng sự lấy kích thước cơ thể của 17 208 chi động vật biển từ sách và bài báo rồi đổi ra thể tích [@heim2015].

*Đối chứng.* Một mô hình trên máy tính, trong đó kích thước chỉ trôi ngẫu nhiên từ một khởi đầu nhỏ. Nếu đường cong thật nằm trong khoảng của mô hình thì không cần nguyên nhân nào khác.

*Kết quả.* Thể tích trung bình tăng gấp 150 lần. Cái nhỏ nhất giảm chưa tới 10 lần, còn cái lớn nhất tăng hơn 100 000 lần. Mô hình trôi ngẫu nhiên không đạt tới mức ấy.

*Loại trừ.* Khả năng sự trôi từ một khởi đầu nhỏ là toàn bộ nguyên nhân.

*Còn bỏ ngỏ.* Vì sao những nhóm có cơ thể lớn lại phát triển hơn. Phần lớn mức tăng có được vì các lớp gồm động vật lớn thêm nhiều chi hơn các lớp khác, chứ không vì từng dòng lớn lên.
:::

Hãy đọc kết quả này bằng phép thử của cái nhỏ nhất. Cái nhỏ nhất không tăng. Vậy đây không phải là một lực đẩy lên mọi dòng. Đây là một điều thứ ba: các nhóm khác nhau ở số chi thêm vào và mất đi, và ở vùng biển này, trong quãng thời gian này, những nhóm động vật lớn thêm được nhiều hơn. Đó là một xu hướng có nguyên nhân mà vẫn không có đích, và nó không làm cho con cá ngừ tốt hơn con ốc.

Đây là câu trả lời cho câu dự đoán thứ hai của bạn. Trung bình tăng không cho thấy lớn hơn là tốt hơn. Trước hết hãy hỏi về cái nhỏ nhất, rồi hỏi những nhóm nào đã thêm được.

## Còn chúng ta?

Trên dải mười mét, toàn bộ thời gian của chính loài chúng ta là 0,66 milimét cuối cùng. Những xương già nhất được đặt gần điểm khởi đầu ấy đến từ Jebel Irhoud ở Maroc, 315 000 năm tuổi, sai số 34 000 năm [@hublin2017]. Tập E5 kể câu chuyện đó ([[hominin>|tông Người]]).

Ta dễ muốn đặt mốc này ở đầu mũi tên. Nhưng mỗi loài đang sống đều đứng ở cuối một dòng không đứt đoạn, dài ngang với dòng của ta: con vi khuẩn trên da bạn, con ốc, ngọn cỏ. Kho hoá thạch cho thấy một bụi cây mà mọi đầu cành đều chạm tới hôm nay. Nếu tiểu hành tinh bay trượt, hay nếu kỉ Permi kết thúc mà không có dung nham Siberia, thì ở đây đã là những đầu cành khác. Ta không thể cho nó chạy lại để xem.

::: check chk:e4-16-minimum-test
Trong một họ bọ cánh cứng, kích thước trung bình tăng gấp đôi trong 20 triệu năm. Loài nhỏ nhất cũng tăng gấp đôi. Đó là loại xu hướng nào, và tiếp theo bạn sẽ tìm gì?
:::

::: check chk:e4-16-start-in-the-middle
Hãy chơi trò này với mọi quân cờ đặt ở bậc 50 của một cầu thang một trăm bậc. Trung bình ra sao trong những vòng đầu?
:::

Bạn vừa đọc kho hoá thạch ở thang của các đại. Phần ngắn tiếp theo đi qua mọi thang của nó.
