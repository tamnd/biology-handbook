---
title: Hai đội và một bản nháp
source: content/F9-history-of-biology/13-genomes-and-machines/03-two-teams-and-one-draft.md
source_hash: "c98dcf36"
translator: agent:f9-ch13
reviewed_by: ""
---

Ngày 26 tháng 6 năm 2000, sau mười giờ sáng ít phút, Tổng thống Clinton phát biểu trong Phòng Đông của Nhà Trắng. Thủ tướng Anh Tony Blair tham dự qua vệ tinh. Francis Collins nói thay cho dự án công, và Craig Venter nói thay cho công ty Celera. "Chúng ta có mặt ở đây để mừng việc hoàn thành cuộc khảo sát đầu tiên về toàn bộ hệ gene người", tổng thống nói [@whitehouse2000, bản dịch của sách này; trong chương này mọi lời trích đều dịch từ tiếng Anh]. Hai đội đứng đó trong cùng một ngày, dù suốt hai năm mỗi bên đều cố về trước. Các nhà sử học đã viết về việc trận hoà ấy được dàn xếp như thế nào [@maxsonjones2018].

Cuộc cãi vã có một cốt lõi khoa học: làm sao ghép một văn bản 3 000 triệu chữ từ những mẩu vụn 500 chữ? @fig:f9-13-two-strategies cho thấy hai câu trả lời. Các nhóm công trước hết cắt hệ gene thành những mảnh lớn, tìm thứ tự của chúng trên một bản đồ, rồi đọc từng mảnh lớn bằng các mẩu vụn. Mỗi mẩu vụn chỉ có thể thuộc về mảnh của nó. Năm 1998, Venter tuyên bố một cuộc đua và muốn bỏ qua tấm bản đồ [@maxsonjones2018]. Hãy cắt cả hệ gene một cách ngẫu nhiên, đọc hai đầu của các mảnh cắt ra, và để máy tính tìm những chỗ gối nhau. Đó là [shotgun cả hệ gene]{.idx}.

Như vậy có hợp lí không? Năm 1995, một nhóm có Venter và Hamilton Smith đã đọc trọn một vi khuẩn theo cách này, 1 830 137 cặp base, không lập bản đồ trước [@fleischmann1995]. Nhưng hệ gene người dài hơn thế trên một nghìn lần, và đầy những đoạn lặp. Khi hai nơi có cùng một nghìn chữ, một mẩu 500 chữ không cho bạn biết nó đến từ nơi nào. Đó là nỗi lo của các nhóm công [@waterston2002].

::: figure fig:f9-13-two-strategies {fig=f9-13-two-strategies width=1 alt="Hai cột. Cột trái, từng dòng một: một thanh dài được cắt thành năm mảnh lớn gối lên nhau, xếp đúng thứ tự bên dưới; rồi một mảnh lớn được cắt thành những mẩu vụn, và các mẩu vụn ghép thành một dải. Cột phải, shotgun cả hệ gene: cùng thanh dài ấy bị cắt ngay thành nhiều mẩu vụn; các mẩu ghép thành hai dải có một khe ở giữa, và một khối xám đánh dấu đoạn lặp ở chỗ khe."}
Hai cách đọc một hệ gene từ các mẩu vụn. Các khối xám là một đoạn lặp, cùng những chữ ấy ở hai nơi. Có bản đồ, hai bản lặp nằm trong hai mảnh lớn khác nhau. Không có bản đồ, máy tính có thể dừng ở đoạn lặp hoặc nối nhầm hai đầu. Không theo tỉ lệ.
:::

Cả hai bản nháp ra mắt tháng 2 năm 2001, bản công trên *Nature* và bản của Celera trên *Science*. Celera đã đọc 14,8 nghìn triệu chữ trong chín tháng, qua 27 271 853 mẩu vụn, từ DNA của năm người. Bài báo của họ cho biết họ cũng lấy trình tự công, vốn miễn phí cho mọi người, và dùng máy tính cắt nó thành những mẩu 550 chữ [@venter2001].

::: example ex:f9-13-coverage (Mỗi chữ được đọc bao nhiêu lần?)
Celera đọc $u = 1.48 \times 10^{10}$ chữ trong $b = 27271853$ mẩu vụn. Một mẩu có trung bình $u/b = 543$ chữ. Phần hệ gene ghép được dài $z = 2.91 \times 10^9$ chữ. Vậy trung bình mỗi chữ được đọc $x = u/z = 5.09$ lần. Bài báo ghi 5,11. Các mẩu cắt từ trình tự công thêm 2,9 lần, nên tất cả cộng lại là $5.1 + 2.9 = 8.0$, đúng như bài báo nói. Hơn một phần ba số chữ trong bản ghép ấy đến từ đội kia.
:::

Vậy phương pháp shotgun đã được thử thách chưa? Năm 2002, Robert Waterston, Eric Lander và John Sulston trả lời là chưa: cùng với các mẩu công, thứ tự công cũng đi vào, ẩn trong cách các mẩu được cắt. Họ không nói rằng phương pháp ấy không thể thành công [@waterston2002]. Eugene Myers và các đồng nghiệp ở Celera đáp rằng chính dữ liệu của họ đã định hình bản ghép, và đồng ý rằng đó không phải một lần dùng phương pháp ở dạng thuần tuý [@myers2002]. Những hệ gene người về sau trong chương này, của năm 2022 và 2023, được máy tính ghép mà không cần một tấm bản đồ mảnh lớn như thế, nhưng từ những mẩu dài hơn nhiều [@nurk2022; @liao2023].

## Làm sao chúng ta biết? Hệ gene đã trọn vẹn năm 2003 chưa?

Ngày 14 tháng 4 năm 2003, viện ở Hoa Kì thông báo dự án đã hoàn thành [@nhgri2003release]. Một thông cáo báo chí thì gần với sự kiện. Nhưng nó nói thay cho những người đã làm công việc ấy, đúng vào ngày họ thành công. Vì vậy hãy đọc xem nó đếm cái gì. @tbl:f9-13-complete đặt nó cạnh các bài báo.

| Năm | Nguồn nói gì | Nguồn |
| --- | --- | --- |
| 2000 | bản nháp, 90 phần trăm hệ gene, hơn 150 000 khe | tờ thông tin của viện |
| 2003 | khoảng 99 phần trăm các phần có chứa gene, chưa đến 400 khe | thông cáo báo chí |
| 2003 | 92 phần trăm cả hệ gene | tờ thông tin, viết về sau |
| 2004 | 2,85 nghìn triệu chữ, 341 khe, khoảng 1 lỗi trong 100 000 chữ | bài báo của nhóm công |
| 2022 | 3,055 nghìn triệu chữ, không còn khe, không có nhiễm sắc thể Y | bài báo của một nhóm mới |

: Trọn vẹn đến đâu, và theo thước đo của ai? {#tbl:f9-13-complete}

Bản thông cáo trung thực: nó nêu rõ các phần có gene, và các khe [@nhgri2003release; @nhgri2024hgp; @ihgsc2004]. 8 phần trăm còn thiếu phần lớn nằm trong những đoạn lặp dài mà phương pháp năm 2003 không vượt qua được. Năm 2022, một nhóm lấp kín chúng bằng những máy mới đọc được các đoạn dài, trên một dòng tế bào chứ không phải trên DNA của một người đang sống [@nurk2022]. Vậy câu đứng vững được là câu này: năm 2003 dự án đạt mục tiêu mà nó đã đặt ra, và 8 phần trăm vẫn chưa được đọc.

::: check chk:f9-13-gap-count
Bản nháp năm 2000 phủ 90 phần trăm hệ gene, và trình tự năm 2003 phủ 92 phần trăm. Công việc của ba năm đã cải thiện điều gì, nếu tỉ lệ tăng ít như vậy?
:::

Công ty đã làm thay đổi điều gì? Tháng 10 năm 1998, một kế hoạch công mới đặt thời điểm kết thúc vào năm 2003 chứ không phải 2005 [@nhgri-timeline]. Celera cũng giữ một số gene theo hợp đồng trong nhiều nhất hai năm, cho đến khi dự án công đọc lại chúng. Nhà kinh tế Heidi Williams so sánh 1 682 gene như thế với các gene khác. Trong những năm sau, nghiên cứu và xét nghiệm về chúng ít hơn từ 20 đến 30 phần trăm. Bà nhắc rằng điều này không phân định được xét chung công ty đã làm lợi hay làm hại nhiều hơn [@williams2013].
