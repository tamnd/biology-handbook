---
title: Đồng hồ trong ống
source: content/F5-mathematical-models-in-biology/08-rhythms/06-a-clock-in-a-tube.md
source_hash: "ac68e4d8"
translator: agent:f5-ch08
reviewed_by: ""
---

Một cái ao xanh vì vi khuẩn lam. Chúng sống nhờ ánh sáng, nên sẵn sàng cho buổi sáng là có lợi, và nhiều loài trong số chúng mang một cái đồng hồ. Đồng hồ được biết rõ nhất là của *Synechococcus elongatus*, một tế bào dài vài phần nghìn milimét. Suốt đêm nó chạy tiếp không cần mặt trời, với chu kì khoảng một ngày.

Trong nhiều năm người ta nghĩ đồng hồ trong tế bào phải có gene: một protein hãm gene của chính nó, với độ trễ do phải làm RNA thông tin rồi làm protein. Năm 2005 hai báo cáo đi ngược lại điều này. Trong những tế bào được giữ trong tối, phosphate trên protein KaiC vẫn lên xuống khi việc tạo ra RNA thông tin hoặc tạo ra protein bị chặn [@tomita2005]. Rồi đến cái ống ở trang đầu của chương này, với KaiA, KaiB, KaiC và [[atp>|ATP]] [@nakajima2005].

## Bốn dạng theo một thứ tự cố định

KaiC là một vòng gồm sáu phần bằng nhau. Mỗi phần có thể mang phosphate ở hai chỗ, một threonine và một serine nằm cạnh nó, ở đây gọi là T và S. Vậy có bốn dạng: không có, chỉ ở T, ở cả hai, và chỉ ở S. Michael Rust và cộng sự đo bốn dạng này qua một ngày và thấy chúng đến theo một thứ tự [@rust2007]. @fig:f5-08-kai-cycle vẽ chúng thành một vòng.

Một ngày của KaiC diễn ra như sau:

1. **Không có phosphate.** KaiA bám vào một phần của KaiC và giúp nó tự gắn phosphate của ATP lên mình.
2. **T, rồi cả hai.** Chỗ T được lấp trước, rồi đến chỗ S.
3. **Chỉ còn S.** Phosphate ở T rời đi trước. Ở dạng này KaiC bắt lấy KaiB.
4. **Cái phanh.** KaiB trên KaiC gắn KaiA và giữ nó lại. Không có KaiA tự do thì không KaiC nào nhận phosphate, nên tất cả đi tiếp tới chỗ mất nó.
5. **Lại tự do.** Khi S cũng đã mất phosphate, KaiB buông ra. KaiA tự do, và một ngày mới bắt đầu.

::: figure fig:f5-08-kai-cycle {fig=f5-08-kai-cycle width=1 alt="Bốn ô xếp thành vòng, nối bằng mũi tên nét liền. Mỗi ô có hai chỗ, T và S. Lần lượt chúng không mang phosphate, mang ở T, ở cả hai, và ở S. Một ô KaiA với mũi tên đứt nét và dấu cộng đẩy hai bước đầu. Một ô KaiB cạnh dạng cuối dẫn tới KaiA với dấu trừ."}
Bốn dạng của KaiC và cái phanh đến trễ. Dấu cộng: giúp. Dấu trừ: kìm lại. Dạng có S đến muộn trong vòng, và nó làm dừng chỗ khởi đầu của vòng.
:::

Hãy tìm hai phần của câu trả lời của chương này. Điều hoà ngược âm tính đi từ dạng S qua KaiB tới KaiA, kẻ giúp bước đầu tiên. Độ trễ là quãng đường từ bước đầu tiên tới dạng S. Một phân tử phải qua ba thay đổi chậm trước khi nó đạp được phanh.

Thứ tự này có một ích lợi mà một bước đơn lẻ không có. Ở giữa đường lên và ở giữa đường xuống, có thể đều là một nửa KaiC mang phosphate. Nhưng các dạng thì khác: trên đường lên là T, trên đường xuống là S. Vậy cái ống giữ hai con số chứ không phải một, và trạng thái có thể đi theo một vòng, như trong @sec:a-loop-that-draws-itself.

## Đi cùng bước

Một cái ống chứa vô số vòng KaiC. Nếu mỗi vòng giữ giờ riêng, chúng sẽ trôi xa nhau, và rồi tỉ lệ phosphate sẽ phẳng đi, dù từng vòng vẫn cứ quay.

::: evidence ev:f5-08-tube (Cái ống có tự giữ giờ không?)
*Câu hỏi.* Dao động trong ống có đi tiếp mà không phai không, và điều gì giữ các phân tử lại với nhau?

*Phương pháp.* Nhóm của Takao Kondo trộn các protein với ATP và lấy mẫu trong ống nhiều ngày. Họ cũng trộn những mẫu đang ở các giờ khác nhau [@ito2007].

*Đối chứng.* Các mẫu cùng một giờ, được xử lí y như thế.

*Kết quả.* Nhịp đi tiếp mười ngày và hơn nữa mà không phai. Đầu chặng đi xuống, các vòng KaiC trao đổi các phần với nhau, và điều này đưa những mẫu khác giờ về cùng bước.

*Loại trừ.* Gene, RNA thông tin, ánh sáng và tế bào như là nguồn của nhịp này.

*Còn bỏ ngỏ.* Trong tế bào, chính các protein ấy còn tác động lên các gene, và cái ống không cho thấy được điều đó thêm vào những gì.
:::

Cái phanh cũng giúp giữ cùng bước. KaiC nào đã tới dạng S thì gắn KaiA của tất cả, nên những phân tử chạy trước bắt những phân tử khác phải chờ. Một cái phanh chung kéo cả đám đông lại với nhau.

## Chiếc đồng hồ không để ý tới độ ấm

Phần lớn các phản ứng của sự sống chạy nhanh hơn hai đến ba lần trong nước ấm hơn 10 độ. Một chiếc đồng hồ như thế sẽ là một cái nhiệt kế. Ở 25 °C cái ống cần 22 giờ cho một vòng, còn ở 35 °C nó cần 20 giờ [@vandervlist2025].

::: example ex:f5-08-warmth (Cái ống ít để ý đến đâu)
Tốc độ tỉ lệ với một chia cho chu kì, nên thêm 10 độ làm đồng hồ nhanh hơn
$$ \frac{22}{20} = 1.1, $$
lần, tức là 10 phần trăm. Một phản ứng tăng tốc gấp đôi sẽ đi từ 22 giờ xuống 11 giờ. Vòng của @sec:three-genes-in-a-ring sẽ làm như vậy: ở đó tốc độ $g$ lớn hơn thì chu kì ngắn lại theo cùng mức độ.
:::

Cái ống làm điều này thế nào thì vẫn đang được nghiên cứu. Một manh mối là KaiC tự nó đã chậm. Mỗi phần của vòng chỉ cắt khoảng 15 phân tử ATP trong một ngày, trong khi nhiều enzyme cắt chừng ấy trong một giây. KaiB cũng góp phần làm trễ: nó phải đổi cách gấp trước khi gắn được [@fang2024]. Và chu kì nằm trong protein, vì thay một amino acid trong KaiC cho ra những chu kì từ 15 đến 158 giờ [@sasai2022].

Ở một điểm, cái ống giống lồng ruồi. Nhịp không nằm trong một phần riêng nào. Lấy ra một trong ba protein thì không còn dao động nữa.

## Cần những gì

Một bài tổng quan về đồng hồ trong ống nêu bốn điều kiện cho một nhịp [@vandervlist2025]. Bạn đã gặp từng điều kiện trong chương này.

| Điều kiện | Trong vòng gene | Trong ống |
| --- | --- | --- |
| Điều hoà ngược âm tính | số phanh là số lẻ | dạng S, KaiB, ít KaiA tự do hơn |
| Độ trễ | ba bước, bước nào cũng phải tích lại | dãy các dạng, KaiC chậm, KaiB chậm |
| Phản ứng không phải đường thẳng | $s > 2$, nên $n > 2$ | ít dạng S thì chẳng làm gì mấy, nhiều thì làm dừng tất cả |
| Các khoảng thời gian hợp nhau | những tuổi thọ gần bằng nhau | không bước nào nhanh hơn hẳn các bước khác |

Dòng cuối đáng để nghĩ thêm. Nếu một trong ba protein của vòng có tuổi thọ ngắn hơn hai protein kia một nghìn lần, nó bám theo ngay lập tức và không thêm độ trễ nào. Khi ấy còn lại hai bước, và trong mô hình này một vòng có hai bước chờ sẽ lắng lại.

Điều gì sẽ cho thấy câu chuyện của cái ống là sai? Nếu đường đi xuống là do thiếu KaiA tự do, thì thêm KaiA mới vào giữa đường xuống phải biến nó thành đường lên. Và KaiB phải không làm gì cả chừng nào còn ít phần KaiC ở dạng S. Rust và cộng sự đã làm cả hai phép thử, và cả hai đều cho kết quả như thế [@rust2007].

::: check chk:f5-08-which-part-is-late
Hãy nêu điều hoà ngược âm tính và độ trễ trong ống, mỗi thứ một câu. Bạn sẽ bỏ protein nào ra để cái phanh ngừng làm việc, và khi đó tỉ lệ phosphate sẽ ra sao?
:::

::: check chk:f5-08-no-fading
Trung bình của một trăm chiếc đồng hồ, chiếc nào cũng chạy tốt, có thể phẳng đi. Bằng cách nào? Và việc trao đổi các phần giữa các vòng làm gì để chống lại điều đó?
:::
