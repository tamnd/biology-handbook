---
title: Dữ liệu mà phép khớp chưa thấy
source: content/F5-mathematical-models-in-biology/15-criticism/03-data-the-fit-has-not-seen.md
source_hash: "0ee2588a"
translator: agent:f5-ch15
reviewed_by: ""
---

Cuối năm học, giáo viên không ra đề bằng những bài mà cả lớp đã làm trong giờ. Một học sinh học thuộc lòng đáp án sẽ được điểm rất cao. Mô hình cũng có thể học thuộc lòng, nếu nó có đủ tham số.

Giả sử có người bênh vực quy tắc đồng hồ: "Mỗi dòng có chiếc đồng hồ của riêng nó. Hãy khớp một hệ số $c$ cho mỗi dòng, và chỗ sai sẽ nhỏ lại." Như vậy là 160 hệ số thay cho một. Hãy thử xem. Lấy vài tế bào đầu của mỗi dòng cho phép khớp, và để riêng mọi tế bào về sau.

| Số tế bào mỗi dòng trong phép khớp | Một $c$ chung: mức sai trên tế bào đã thấy | trên tế bào chưa thấy | Một $c$ cho mỗi dòng: mức sai trên tế bào đã thấy | trên tế bào chưa thấy |
| --- | --- | --- | --- | --- |
| 1 | 0,52 | 0,79 | 0,00 | 0,94 |
| 3 | 0,78 | 0,78 | 0,68 | 0,88 |
| 10 | 0,78 | 0,78 | 0,77 | 0,79 |

Các con số là mức sai điển hình tính bằng µm, từ lần chạy của chúng tôi trên dữ liệu mở. Hãy đọc dòng đầu. Khi mỗi dòng có một tế bào trong phép khớp, hệ số riêng của dòng khớp đúng tuyệt đối với tế bào ấy. Mức sai bằng không, không phép khớp nào tốt hơn được. Trên những tế bào đến sau, chính mô hình này lại tệ hơn mô hình có một hệ số. Nó đã coi sự ngẫu nhiên của từng tế bào là tính chất của cả dòng.

Có thêm tham số, một phép khớp có thể đến gần dữ liệu mà nó thấy hơn. Nó không thể đi xa ra, vì các giá trị cũ vẫn được phép dùng. Vậy mức sai nhỏ trên dữ liệu đã thấy không cho biết mô hình giàu hơn là tốt hơn. Mức sai trên dữ liệu chưa thấy mới cho biết. Khớp theo nhiễu như thế gọi là quá khớp (*overfitting*).

## Làm sao giữ cho dữ liệu chưa bị thấy

Hãy quyết định để riêng cái gì trước khi khớp, và chỉ nhìn vào đó một lần. Nếu bạn sửa mô hình sau mỗi lần nhìn, dữ liệu ấy không còn là dữ liệu chưa thấy.

Hãy để riêng cả đơn vị chứ không phải từng chấm. Các tế bào của một dòng là họ hàng. Chiều dài lúc mới sinh của con giống với chiều dài lúc mới sinh của mẹ. Nếu cứ hai tế bào bạn để riêng một, phép khớp đã thấy mẹ và con của mỗi tế bào trong phép thử, và phép thử quá dễ dãi. Vậy hãy chia theo dòng.

Đây là phép thử ấy cho quy tắc đồng hồ và quy tắc thước đo. Khớp cả hai trên một nửa số dòng, 5 520 tế bào, rồi thử trên nửa còn lại. Quy tắc đồng hồ sai 0,78 µm trên cả tế bào đã thấy lẫn chưa thấy. Quy tắc thước đo sai 0,71 và 0,73. Không quy tắc nào kém hẳn đi, vì một tham số không có chỗ cho nhiễu.

Nhưng cả hai mô hình đều sai, như các đồ thị phần dư đã cho thấy. Vậy loại dữ liệu chưa thấy này tìm ra được mô hình học thuộc lòng. Nó không tìm ra được mô hình sai ở mọi nơi theo cùng một cách. Muốn thế bạn cần dữ liệu thuộc loại khác.

## Một nơi khác, một câu hỏi khác

**Một nhiệt độ khác.** Lấy $c = 2.155$ từ 37 °C và dùng nó ở 27 và 25 °C mà không khớp lại. Tính trung bình, nó chỉ sai chiều dài lúc phân chia 0,03 và 0,04 µm. Nhưng giờ bạn đã biết sự ăn khớp này không thể trượt: trong mọi dòng đứng yên, $c f$ bằng 1, và phần $f$ gần như giống nhau ở cả ba nhiệt độ. Bây giờ hãy nhìn các phần dư. Ở 27 và 25 °C chúng giảm từ tế bào sinh ra ngắn đến tế bào sinh ra dài, khoảng 1,1 µm cho mỗi micrômét, gần như ở 37 °C. Khuôn mẫu trở lại ở những tế bào mới, ở nhiệt độ khác, nên nó không phải là tình cờ.

**Một câu hỏi khác.** Phép thử mạnh nhất hỏi một điều mà không ai dùng trong phép khớp. Quy tắc đồng hồ được khớp với hai số trung bình. Hãy hỏi nó về độ phân tán giữa các dòng sau 68 thế hệ.

Trong quy tắc đồng hồ, mỗi thế hệ nhân chiều dài với $c f$, trung bình bằng 1, rồi với một hệ số ngẫu nhiên. Không có gì trong quy tắc nhớ chiều dài nào là bình thường. Một tế bào sinh ra dài quá 20 phần trăm có những đứa con quá dài, và con của chúng cũng vậy. Những cái ngẫu nhiên cộng dồn lại như trong một [[random-walk>|bước đi ngẫu nhiên]].

::: example ex:f5-15-spread-of-the-timer (Các dòng phải cách nhau bao xa)
Từ lần sinh này đến lần sinh sau, lôgarit tự nhiên của chiều dài thay đổi ngẫu nhiên, với [[standard-deviation>|độ lệch chuẩn]] $0.157$ ở 37 °C. Nếu các thay đổi độc lập với nhau, bình phương của chúng cộng lại, và sau $68$ thế hệ độ lệch chuẩn là
$$ 0.157 \times \sqrt{68} = 1.29. $$
Đổi số này trở lại thành một hệ số:
$$ \exp(1.29) = 3.6. $$
Vậy khoảng hai phần ba số dòng phải nằm trong phạm vi nhân hoặc chia cho 3,6 so với mức giữa, và một phần ba còn đi xa hơn nữa. Hai đường cong của @fig:f5-15-lineages-apart là dải này.
:::

::: figure fig:f5-15-lineages-apart {fig=f5-15-lineages-apart width=1 alt="Chiều dài lúc mới sinh trên trục lôgarit từ 0,5 đến 10 micrômét theo thế hệ từ 1 đến 69. Hai đường cong mở ra như cái kèn từ 2,1 micrômét đến 0,58 và 7,7. Các cột chấm của các dòng ở trong một dải nằm ngang giữa khoảng 1,5 và 4 suốt quãng đường."}
Chiều dài lúc mới sinh của 160 dòng ở 37 °C, cứ bốn thế hệ lấy một. Trục đứng là trục lôgarit. Hai đường cong chứa hai phần ba số dòng nếu quy tắc đồng hồ đúng. Dữ liệu từ [@tanouchi2017].
:::

Các chấm cho thấy điều đã xảy ra. Ở thế hệ 69, tế bào mới sinh ngắn nhất dài 1,49 µm và dài nhất 3,70 µm. Độ lệch chuẩn của lôgarit là 0,157, tức một hệ số 1,17, gần như ở những thế hệ đầu. Các dòng không tách xa nhau. Có thứ gì trong tế bào nhớ thế nào là bình thường, và quy tắc đồng hồ không có thứ đó.

Quy tắc đồng hồ nói đúng các số trung bình và nói sai điều này. Các số trung bình là một phần của phép khớp, còn độ phân tán thì không.

::: check chk:f5-15-which-unseen
Bạn khớp một đường cong với chiều cao của 30 đứa trẻ, mỗi em được đo mỗi năm một lần từ 6 đến 12 tuổi. Bạn muốn biết nó nói trước tốt đến đâu cho một đứa trẻ bạn chưa gặp. Bạn để riêng cái gì: một năm của mỗi em, hay mọi năm của vài em? Còn nếu bạn muốn biết nó làm tốt đến đâu cho tuổi 13 thì sao?
:::

::: check chk:f5-15-spread-after-sixteen
Trong 16 thế hệ, quy tắc đồng hồ để các dòng trôi xa nhau bao nhiêu lần? Dùng 0,157 cho một thế hệ.
:::
