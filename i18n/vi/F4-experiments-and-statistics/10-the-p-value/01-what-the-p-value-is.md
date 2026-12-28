---
title: Giá trị p là gì
source: content/F4-experiments-and-statistics/10-the-p-value/01-what-the-p-value-is.md
source_hash: 74ebf8fc
translator: agent:f4-ch10
reviewed_by: ""
---

Hãy bắt đầu từ nơi Chương 9 dừng lại. Bạn đã cho một nhóm chuột uống thuốc và một nhóm đối chứng uống giả dược, rồi bạn đo nhịp tim nghỉ của mọi con chuột. Nhóm thuốc ra thấp hơn 8 nhịp mỗi phút. Khoảng cách 8 ấy là kết quả của bạn. Câu hỏi là một khoảng cách cỡ đó có phải dấu hiệu của một hiệu ứng thật, hay là kiểu khoảng cách mà ngẫu nhiên tung ra khi thuốc không làm gì và hai nhóm chỉ khác nhau do may rủi của lần bốc.

Phép xáo đã trả lời nửa sau của câu hỏi đó. Bạn gộp tất cả chuột, chia chúng thành hai nhóm cùng cỡ một cách ngẫu nhiên, tính khoảng cách, và làm vậy nhiều lần. Mỗi lần xáo phá vỡ mọi liên hệ thật giữa thuốc và nhịp tim, nên các khoảng cách bạn thu được là các khoảng cách của một thế giới nơi thuốc không làm gì. Gộp lại chúng tạo nên phân phối không: một cái gò các khoảng cách tụ quanh số không, rộng hay hẹp tùy chuột biến thiên bao nhiêu. Khoảng cách thật 8 của bạn nằm đâu đó trên cái gò ấy.

Giờ hãy đọc một con số khỏi bức tranh. Đếm các lần xáo cho một khoảng cách xa số không ít nhất bằng số 8 của bạn, rồi chia cho số lần xáo. Tỉ lệ ấy là mức độ ngẫu nhiên tự nó, khi không có hiệu ứng thật, vươn xa bằng kết quả của bạn bao lâu một lần. @fig:f4-10-tail cho thấy nó như cái đuôi tô bóng của phân phối không.

::: figure fig:f4-10-tail {fig=f4-10-tail width=0.9 alt="Một biểu đồ tần suất của mười nghìn hiệu nhịp tim đã xáo, có dạng một cái gò tụ quanh khoảng cách không và chạy từ khoảng âm mười hai tới cộng mười hai nhịp mỗi phút. Một đường thẳng đứng liền nét đứng ở cộng tám, mang tiêu đề khoảng cách bạn thấy. Các cột ở cộng tám trở ra, ngoài trong đuôi phải, được tô bóng, và một tập cột tương ứng ở âm tám trở ra trong đuôi trái cũng được tô bóng. Các nhãn với một mũi tên tới mỗi đuôi tô bóng đọc giá trị p là tỉ lệ các lần xáo nằm ngoài này, và ngoài này. Một ghi chú đọc ba trăm hai mươi trên mười nghìn lần xáo đạt xa như vậy, nên p vào khoảng không phẩy không ba."}
Giá trị p như một cái đuôi của phân phối không. Cái gò là mười nghìn khoảng cách mà ngẫu nhiên tung ra khi các nhãn đã được xáo. Khoảng cách thật 8 của bạn là đường thẳng đứng. Các cột tô bóng, từ 8 ra tới cuối ở cả hai phía, là các lần xáo vươn xa số không ít nhất bằng kết quả của bạn. Tỉ lệ của chúng trong tất cả các lần xáo là giá trị p.
:::

Hai cái đuôi tô bóng, không phải một, mang ý tưởng về một kết quả xa cái không-hiệu-ứng ít nhất bằng. Trước phép thử bạn chưa biết thuốc sẽ thiên về nhóm nào, nên một khoảng cách 8 theo hướng kia hẳn cũng khiến bạn ngạc nhiên ngang vậy. Một kết quả ít nhất cực đoan bằng nghĩa là xa số không ít nhất bằng theo cả hai hướng, nên bạn đếm cả hai đuôi. Đây là điều một phép thử hai phía làm, và nó là mặc định trung thực khi bạn chưa gọi hướng từ trước.

::: definition def:f4-10-p-value (Giá trị p)
**Giá trị p** là xác suất, tính dựa trên giả định phép điều trị không làm gì, của một kết quả xa cái không-hiệu-ứng ít nhất bằng cái bạn thấy. Trong phép xáo nó là tỉ lệ các kết quả đã xáo vươn xa số không ít nhất bằng kết quả thật của bạn. Một giá trị p nhỏ nghĩa là ngẫu nhiên tự nó, khi không có hiệu ứng thật, hiếm khi cho một kết quả cực đoan đến thế, nên dữ liệu khớp kém với ý tưởng không có hiệu ứng. Một giá trị p lớn nghĩa là ngược lại: ngẫu nhiên thường vươn xa thế, và dữ liệu không cho lí do nào để loại bỏ không có hiệu ứng.
:::

Giả định đặt ở đầu câu đó là toàn bộ của nó. Giá trị p được tính trong một thế giới dựng lên nơi phép điều trị không làm gì, thế giới của phép xáo. Nó hỏi dữ liệu của bạn kì lạ đến đâu trong thế giới ấy. Tự nó, nó không nói gì về việc thế giới ấy có phải thế giới thật hay không. Giữ giả định trong tầm mắt là điều chặn các cách đọc mà phần sau cảnh báo.

::: example ex:f4-10-count-tail (Đọc một giá trị p khỏi phép xáo)
Bạn đã xáo các nhãn mười nghìn lần. Trong số đó, 320 lần xáo cho một khoảng cách xa số không ít nhất bằng khoảng cách thật 8 nhịp mỗi phút của bạn. Giá trị p là tỉ lệ vươn xa thế:
$$ p = \frac{320}{10000} = 0.032. $$
Vậy trong một thế giới nơi thuốc không làm gì, khoảng 3 lần xáo trên mỗi 100 vươn xa bằng dữ liệu của bạn. Khoảng cách bạn thấy nằm về phía ít gặp của thế giới ấy, dù nó không hiếm. Liệu 0,032 có đủ đáng ngạc nhiên để hành động hay không là việc của @sec:the-line-you-draw. Bản thân con số đọc thẳng khỏi cái đuôi, không cần phép thử nào thêm.
:::

Một giá trị p không bao giờ ra đúng bằng không từ một phép xáo, bởi ít nhất chính kết quả của bạn là một trong các lần đếm. Càng chạy nhiều lần xáo, bạn càng đọc được con số tinh hơn, xuống tới một sàn đặt bởi số lần xáo bạn đã làm. Với các phép thử của những chương phía trước bạn sẽ thường đọc giá trị p khỏi một đường cong đã biết thay vì khỏi một phép xáo, nhưng ý nghĩa không đổi: nó là tỉ lệ đuôi của phân phối không, tỉ lệ của thế giới không-hiệu-ứng nằm xa ít nhất bằng dữ liệu của bạn.

::: check chk:f4-10-read-tail
Một phép xáo gồm 5.000 lần gán lại nhãn của một thí nghiệm cây cho 1.150 lần xáo có một khoảng cách xa số không ít nhất bằng khoảng cách thật. Hãy tính giá trị p, và nói trong một câu nó cho bạn biết gì về việc dữ liệu khớp tốt thế nào với không có hiệu ứng.
:::

::: check chk:f4-10-small-large
Hai thí nghiệm báo cáo các giá trị p là 0,002 và 0,4. Với mỗi cái, hãy nói ngẫu nhiên tự nó khi không có hiệu ứng thật sẽ vươn xa bằng dữ liệu thường hay hiếm, và kết quả nào khớp kém hơn với ý tưởng không có hiệu ứng.
:::
