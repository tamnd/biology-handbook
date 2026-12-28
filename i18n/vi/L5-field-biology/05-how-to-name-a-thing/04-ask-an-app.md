---
title: Hỏi một ứng dụng
source: content/L5-field-biology/05-how-to-name-a-thing/04-ask-an-app.md
source_hash: "c09b1146"
translator: agent:l5-ch05
reviewed_by: ""
---

Ở góc phố của cuốn sổ mẫu, một cây con mọc lên từ kẽ nứt dưới chân tường. Nó có hai lá và chưa có hoa. Người viết giơ điện thoại lên, và sau một giây đã có một cái tên với một con số: 91 phần trăm. Nó sẽ nói gì về một chiếc dép?

## Vì sao lúc nào cũng có một cái tên

Từ nhiều tấm ảnh có ghi tên, các chương trình học xem những mẫu cạnh, màu và hình dạng nào đi với cái tên nào. Chúng không đi qua một khoá phân loại, và đa số không nêu lí do.

::: model mod:l5-05-closed-list (Một danh sách đóng) {lean="none: a description of a kind of program in words"}
Chương trình giữ một danh sách tên cố định. Với mỗi tấm ảnh nó cho mỗi cái tên một điểm số, và các điểm của cả danh sách cộng lại bằng 1. Nó in ra cái tên có điểm cao nhất.

*Điều được coi là đúng sẵn.* Cái tên đúng nằm trong danh sách. Tấm ảnh giống những tấm mà chương trình đã học.
:::

Hãy theo dõi một trường hợp nhỏ với những con số tự đặt ra. Một chương trình biết ba loài cây. Với cây con của bạn nó cho ba điểm số 0,70, 0,20 và 0,10, rồi in ra tên thứ nhất với "70 phần trăm". Cây con của bạn là loài thứ tư. Không điểm số nào nói được điều đó, vì không có chỗ cho "không phải loài nào ở đây". Luôn có một cái tên đứng đầu. Con số so sánh các tên trong danh sách với nhau. Nó không cho biết một câu trả lời như thế đúng bao nhiêu lần.

Trong danh sách có gì? Ở iNaturalist, một loài cần ít nhất 100 tấm ảnh từ ít nhất 60 lần quan sát mới được vào. Nếu không loài nào của một chi có đủ, chương trình có thể học chi ấy thay cho loài [@inaturalisthelp]. Vậy một loài cây được nhiều người chụp thì hẳn nằm trong danh sách, còn một con ruồi nhỏ của rừng nhiệt đới thì không. Một số chương trình biết dè dặt: Seek đánh dấu mỗi câu trả lời là đã xác nhận hay chỉ là có thể.

## Chúng đúng bao nhiêu lần?

::: evidence ev:l5-05-five-apps (Năm chương trình và 857 cái cây)
*Câu hỏi.* Các chương trình miễn phí đưa ra đúng tên của một cây dại bao nhiêu lần?

*Phương pháp.* Các nhà sinh thái học chụp 857 cây dại thuộc 277 loài ở Vương quốc Anh. Một nhóm nghiên cứu đưa từng tấm ảnh cho năm chương trình, ở phiên bản năm 2020, và ghi lại những cái tên trả về [@hart2023].

*Đối chứng.* Những người am hiểu cây cỏ đã gọi tên các cây ấy, và chương trình nào cũng thấy cùng những tấm ảnh.

*Kết quả.* Cái tên đầu tiên đúng ở 745 tấm ảnh với chương trình tốt nhất và ở 398 tấm với chương trình kém nhất (@fig:l5-05-apps, phần (a)). Nhóm nghiên cứu nêu 69 phần trăm cho cả năm chương trình gộp lại. Trong 85 phần trăm trường hợp, tên đúng nằm trong năm tên đầu. Seek đánh dấu hai trong ba câu trả lời là đã xác nhận, và nhóm báo cáo rằng tất cả những câu ấy đều đúng.

*Loại trừ.* Việc có thể tin bất cứ chương trình nào đang có trong tay.

*Còn bỏ ngỏ.* Các tên dùng để kiểm tra có đúng không? Những người khác đưa cùng các tấm ảnh ấy cho thêm một chương trình, sửa lại những tên kiểm tra sai hoặc đáng ngờ, và đạt 98,8 phần trăm [@rzanny2024]. Các chương trình thay đổi từ tháng này sang tháng khác, nên những con số này là bức tranh của một thời điểm.
:::

Những cây ấy mọc ở một nước có nhiều ảnh chụp. Với một nhóm khó thì sao? Ở Scotland, Craig Macadam đưa 18 con bọ cánh lông cho năm chương trình. Chúng tìm ra loài trong 22 đến 61 phần trăm, chi trong 33 đến 78, và họ trong 67 đến 94 (phần (b)). Vài chương trình còn đưa ra những loài sống ở Bắc Mỹ [@macadam2026]. Mười tám con là ít, nên đừng tin chữ số cuối. Những con vật nhỏ, nâu và ít được chụp được gọi tên kém hơn cây cỏ, và họ thì dễ hơn loài.

::: figure fig:l5-05-apps {fig=l5-05-apps width=1 alt="Hai biểu đồ thanh. (a) Cây cỏ: số ảnh có tên đầu tiên đúng, trong 857. LeafSnap 745, PlantNet 742, Seek 560, Google Lens 490, PlantSnap 398. (b) Bọ cánh lông: phần trăm đúng cho loài, chi và họ. Obsidentify 61, 78, 94. Google Lens 28, 56, 78. iNaturalist 22, 33, 67."}
(a) Năm chương trình và cùng 857 cái cây [@hart2023]. (b) Ba trong năm chương trình được cho xem 18 con bọ cánh lông, những côn trùng nhỏ màu nâu ở suối [@macadam2026]. Các thanh dài ra khi ta hỏi chương trình ít hơn.
:::

## Ứng dụng là một nhân chứng

1. *Lập danh sách của mình trước.* Khi đó câu trả lời gặp một thứ có thể phản bác nó.
2. *Cho nó ảnh tốt*: toàn thể, một chi tiết, và một tấm từ dưới hay từ phía trước.
3. *Coi năm cái tên đầu là ứng viên*, và kiểm tra dấu hiệu của từng tên trong một cuốn sách cho vùng của bạn.
4. *Ghi tên chương trình và ngày* bên cạnh cái tên, cùng với lí do của chính bạn.

Một chương trình có thể lưu vị trí của mỗi tấm ảnh. Hãy tắt vị trí hoặc làm mờ nó khi ảnh chụp ở nhà hay cho thấy thứ gì hiếm. Bạn đọc dưới 13 tuổi hãy để người lớn tải ảnh lên, hoặc dùng một phiên bản không giữ dữ liệu cá nhân.

Có một nhóm cần một dòng riêng. Một nhóm nghiên cứu đưa 78 cây nấm dại, mỗi cây đã được chuyên gia gọi tên, cho ba chương trình. Chương trình tốt nhất đúng khoảng một nửa [@hodgson2023]. Một cái tên sai cho nấm có thể làm chết người. **Đừng bao giờ ăn cây dại hay nấm dại vì cuốn sách này hay vì một ứng dụng.**

## Mười phút: thử chương trình

Hãy lấy ba vật mà bạn biết chắc tên: một cây trong nhà, một thứ quả trong bếp, một con vật nuôi hay một cây trên phố. Hỏi ứng dụng về từng vật, hai lần, từ hai phía. Rồi cho nó xem một cái thìa. Nó nói gì về cái thìa?

Trong hẻm phố, hãy bước ra khỏi dòng xe trước khi nhìn vào màn hình. Ở ruộng, hãy nhìn chỗ đặt chân. Chụp cây mà không hái, và không chụp người khi chưa hỏi.
