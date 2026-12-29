---
title: Một chương trình dự đoán hình gấp
source: content/F9-history-of-biology/13-genomes-and-machines/06-a-program-that-predicts-folds.md
source_hash: "6a9ae4bd"
translator: agent:f9-ch13
reviewed_by: ""
---

Mùa hè năm 2020, một dãy chữ cái được gửi qua internet đến khoảng một trăm nhóm trên khắp thế giới. Đó là trình tự của một protein, kèm theo hạn chót phải trả lời. Một phòng thí nghiệm đã đo cấu trúc ấy, hoặc sắp đo, và không nói kết quả cho ai. Thường thì các nhóm có ba tuần để nói mỗi nguyên tử nằm ở đâu [@kryshtafovych2021]. Từ năm 1994, cứ hai năm lại có một cuộc thử như vậy. John Moult, Krzysztof Fidelis và những người khác tổ chức nó, dưới tên CASP [@casp2026].

Sao phải nhọc công đến thế? Tập M1 kể một chuỗi amino acid tự gấp lại thành một hình dạng như thế nào, và vì sao điều đó khiến người ta hi vọng tính ra được hình dạng ấy. Có thể thử một chương trình trên một protein đã biết hình dạng, và ở đó trông nó có thể rất tốt. Nhưng người biết đáp án có thể chọn cách làm và hình vẽ hợp với đáp án, dù không có ý xấu nào. Thử nghiệm thuốc cũng có điểm yếu ấy và cũng chữa bằng cách ấy: [[blinding>|làm mù]].

::: definition def:blind-prediction-test (Cuộc thử dự đoán mù) {lean="none: a definition in biology"}
**Cuộc thử dự đoán mù** đòi câu trả lời trước khi sự thật được công khai. Kết quả đo đã có hoặc sắp có, nhưng người dự đoán không xem được. Những người khác so sánh hai bên.
:::

@fig:f9-13-blind-strip cho thấy các bước. Cuộc thử cần nhiều người không bao giờ xuất hiện trên bản tin. Cho vòng năm 2020, 39 nhóm ở 15 nước đã nhường quyền dùng đầu tiên đối với những cấu trúc mới của chính mình [@kryshtafovych2021].

::: mechanism mech:f9-13-blind-strip {fig=f9-13-blind-strip}
1. Một phòng thí nghiệm đo cấu trúc của một protein và giữ kín. Họ chỉ đưa trình tự cho ban tổ chức.
2. Ban tổ chức gửi trình tự cho mọi nhóm, kèm hạn chót.
3. Mỗi nhóm gửi cấu trúc dự đoán của mình trước hạn.
4. Phòng thí nghiệm đưa cấu trúc đã đo cho ban tổ chức.
5. Những người chấm, vốn không tham gia dự đoán, đặt chồng hai cấu trúc lên nhau và cho điểm.

::: figure fig:f9-13-blind-strip {fig=f9-13-blind-strip width=1 alt="Năm ô hình đánh số từ trái sang phải. Một, ô phòng thí nghiệm có một đường gấp khúc và ổ khoá đóng, từ đó đi ra một dải chữ. Hai, dải chữ theo ba mũi tên đến ba nhóm. Ba, ba đường gấp khúc đứt nét đi vào một hộp có tờ lịch. Bốn, ổ khoá mở và đường gấp khúc liền nét đi ra. Năm, đường liền nét và đường đứt nét đặt chồng lên nhau, bên dưới là điểm số."}
Đường đi của một protein qua một cuộc thử mù. Đường liền nét: cấu trúc đã đo. Đường đứt nét: một dự đoán. Không theo tỉ lệ.
:::
:::

Trong một thời gian dài, tiến bộ đến chậm. Một phần của công việc là nói những amino acid nào chạm vào nhau trong hình gấp. Từ năm 2000 đến 2014, chỉ khoảng 20 phần trăm số câu trả lời loại này là đúng, và đến năm 2018 là khoảng 70 phần trăm [@kryshtafovych2021]. Trong vòng năm 2020, một nhóm bỏ xa các nhóm còn lại. Đó là một nhóm của công ty DeepMind ở London, với chương trình AlphaFold 2 [@jumper2021]. Tập M1 kể chương trình hoạt động như thế nào. Ở đây chúng ta hỏi làm sao có thể biết rằng nó làm được.

::: evidence ev:f9-13-blind-test
*Câu hỏi.* Một chương trình có cho ra được cấu trúc của một protein từ trình tự của nó không, với những protein mà chưa ai ngoài một phòng thí nghiệm thấy cấu trúc?

*Phương pháp.* Vòng CASP thứ mười bốn, từ tháng 5 đến tháng 7 năm 2020. Có 97 nhóm từ 19 nước với 215 phương pháp, và họ gửi hơn 67 000 dự đoán cho 52 protein và phức hợp [@kryshtafovych2021].

*Đối chứng.* Các trình tự được gửi đi trước khi cấu trúc được công khai. Mọi nhóm nhận cùng những protein và cùng thời hạn. Người chấm từ bên ngoài làm việc so sánh.

*Kết quả.* Trên một nửa trong số 87 phần được đem ra so sánh, AlphaFold lệch khỏi chuỗi thật nhiều nhất 0,96 ångström. Phương pháp đứng kế tiếp lệch 2,8. Một nguyên tử carbon rộng khoảng 1,4 ångström [@jumper2021].

*Loại trừ.* Khả năng kết quả tốt đến từ việc biết trước đáp án, hoặc từ việc các tác giả chọn những ca dễ.

*Còn bỏ ngỏ.* Bộ protein này nhỏ. Mỗi câu trả lời là một hình dạng, nên cuộc thử cho biết ít về những protein thay đổi giữa các hình dạng.
:::

::: check chk:f9-13-same-list
Vì sao mọi nhóm phải nhận cùng một danh sách protein? Giả sử mỗi nhóm được tự chọn mười protein. Bạn còn biết được điều gì, và không biết được điều gì?
:::

Chính những người chấm viết về kết quả: "Theo nghĩa này, các kết quả là một lời giải cho bài toán cuộn gấp protein cổ điển, ít nhất là đối với protein đơn lẻ" [@kryshtafovych2021, bản dịch của sách này]. Hãy để ý hai giới hạn trong câu ấy, "theo nghĩa này" và "ít nhất". Cũng bài báo đó cho biết có người phản đối từ "lời giải".

Chương trình ấy được làm từ gì? Thầy của nó là các cấu trúc trong Protein Data Bank, khoảng 100 000 protein khác nhau, và những bộ sưu tập trình tự khổng lồ [@jumper2021]. Như vậy, trong hai điều kiện mà lời nói đầu của Dayhoff nêu ra, chỉ một được đáp ứng. Các chương trình máy tính thì đã có. Các lực giữa những nguyên tử thì chưa được tính ra chi tiết. Chương trình học từ các ví dụ xem trình tự và hình dạng đi với nhau ra sao. Nhờ công trình này, Demis Hassabis và John Jumper nhận một nửa giải Nobel Hoá học năm 2024. Nửa kia thuộc về David Baker, cho việc thiết kế protein mới bằng máy tính [@kva2024chemistry]. Một giải Nobel trao cho nhiều nhất ba người. Bài báo năm 2021 có 34 tác giả, và ngân hàng dựa trên công sức của hàng nghìn người.

Năm 2021, nhóm này đưa ra dự đoán cho gần như mọi protein của người. Các cấu trúc đã đo phủ 17 phần trăm số amino acid trong đó. Chương trình dự đoán với độ tin cậy cao cho 58 phần trăm số amino acid; 36 phần trăm, nằm trong phần ấy, đạt mức cao nhất của nó [@tunyasuvunakool2021]. Đến năm 2024, bộ sưu tập công khai có hơn 214 triệu cấu trúc dự đoán [@varadi2024].

Một dự đoán không phải là một phép đo, và ở đây phải giữ hai thứ tách nhau. Năm 2023, Thomas Terwilliger và những người khác đặt các dự đoán lên dữ liệu thô của tinh thể. Họ không hỏi dự đoán có gần một mô hình khác không, mà hỏi nó có khớp với phép đo không. Độ lệch điển hình là 1,0 ångström. Hai tinh thể của cùng một protein lệch nhau 0,6. Khoảng 7 phần trăm số chuỗi bên, ngay cả trong những phần mà chương trình tin chắc, không khớp với dữ liệu. Các tác giả khuyên người đọc coi dự đoán là một giả thuyết, và là một giả thuyết hết sức hữu ích [@terwilliger2024]. Một nhóm khác thử với những protein thay đổi giữa hai hình gấp, và năm 2024 báo rằng chương trình đoán đúng những hình gấp như thế trong khoảng một phần ba số trường hợp [@chakravarty2024].

Bài toán cuộn gấp đã được giải chưa? Điều đó tuỳ vào câu hỏi. Ngày nay một chương trình cho ra được một hình dạng cho phần lớn protein đơn lẻ, và cuộc thử năm 2020 đã cho thấy điều đó. Chuỗi tìm đến hình dạng của nó như thế nào, và nó làm gì trong một tế bào sống, thì vẫn còn tranh luận.
