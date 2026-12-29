---
title: Có đúng là dòng cần tìm không?
source: content/F7-laboratory-methods/10-joining/05-is-it-the-right-clone.md
source_hash: "18c4122c"
translator: agent:f7-ch10
reviewed_by: ""
---

Một khuẩn lạc trắng đã lớn lên trong một ống nước dùng, và người ta đã lấy các vòng ra khỏi tế bào. Bây giờ chúng nằm thành một giọt trong suốt dưới đáy một cái ống nhỏ. Trên nắp ghi "HSP104, dòng 3". Cái nắp nói điều mà ai đó hi vọng. Có bốn phép kiểm tra thường dùng để biết trong giọt có gì, và mỗi phép có thể bị đánh lừa theo cách riêng.

::: compare cmp:f7-10-four-checks (Bốn phép kiểm tra, từ yếu đến mạnh)
| | Đo cái gì | Có thể cho thấy gì | Bỏ sót gì |
| --- | --- | --- | --- |
| 1 cỡ | vòng chạy bao xa trong bản gel sau một nhát cắt | có một thứ dài đúng cỡ ở bên trong | mảnh nào, chiều nào, từng chữ một |
| 2 cắt | độ dài các mảnh sau một nhát cắt trong gene và một trong vòng | bản đồ khớp, và chiều cũng khớp | những thay đổi nhỏ giữa các chỗ cắt |
| 3 sao chép | hai mồi, một trong vòng và một trong gene, có cho ra một mảnh không | gene này nằm cạnh chỗ này, theo chiều này | thay đổi nằm giữa hai mồi; đầu xa của gene |
| 4 trình tự | thứ tự của mọi chữ | từng chữ và cả hai mối nối | trong ống còn gì khác; protein làm được gì |
:::

Bản gel xếp các mảnh DNA theo độ dài, như Chương 7, Điện di trên gel, đã cho thấy: trong cùng thời gian, mảnh ngắn chạy xa hơn. Việc [[polymerase-chain-reaction|sao chép]] của phép thứ ba đến từ Chương 9.

## Một câu đố: cỡ thì đúng mà gene bị ngược

@fig:f7-10-way-round cho thấy các vòng và điều ba bản gel nói về chúng.

::: figure fig:f7-10-way-round {fig=f7-10-way-round width=1 alt="Bên trái, hai vòng dài 4 200 chữ. Ở vòng R gene xanh dương chỉ theo chiều kim đồng hồ và chỗ cắt B của nó nằm gần điểm đầu, cách chỗ cắt B kia 500 chữ. Ở vòng T gene chỉ ngược chiều kim đồng hồ và hai chỗ cắt B cách nhau 1 300 chữ. Bên phải, ba bản gel có thang và các làn E, R và T. Cắt A: E ở 3 000, R và T đều ở 4 200. Cắt B: E ở 3 000, R ở 3 700 và 500, T ở 2 900 và 1 300. Sao chép: chỉ R có một vạch, ở 500."}
Hai vòng cùng cỡ, và ba bản gel. E là vòng rỗng, R là vòng có gene đúng chiều, và T là vòng có gene bị ngược. Một thang gồm các mảnh đã biết chạy ở làn bên trái của mỗi bản gel. Mũi tên cam là hai mồi; độ dài của chúng không theo tỉ lệ. Một ví dụ với các số bịa ra.
:::

::: example ex:f7-10-the-turned-gene (Làn nào cho biết chiều?)
*Các vòng.* Vòng rỗng có 3 000 cặp chữ và gene có 1 200. Enzyme A cắt vòng một lần, ở xa gene. Enzyme B cắt vòng một lần, 300 chữ trước chỗ của đoạn chèn, và nó cắt gene một lần, 200 chữ sau điểm đầu của gene.

*Cắt A.* Vòng rỗng cho một mảnh dài 3 000. Có gene thì nó cho $3000 + 1200 = 4200$, với cả hai chiều. Vậy làn R và làn T trông như nhau. Cỡ thì khớp, và nó không cho biết gì về chiều.

*Cắt B, đúng chiều.* Từ chỗ cắt trong vòng đến chỗ cắt trong gene có $300 + 200 = 500$ chữ. Mảnh kia có $4200 - 500 = 3700$.

*Cắt B, bị ngược.* Bây giờ điểm đầu của gene nằm ở đầu xa. Khoảng cách là $300 + 1200 - 200 = 1300$, và mảnh kia có $4200 - 1300 = 2900$.

*Sao chép.* Một mồi ngồi trong vòng, 100 chữ trước đoạn chèn, và chỉ về phía đoạn chèn. Mồi kia ngồi sâu 400 chữ trong gene và chỉ ngược về điểm đầu của gene. Khi đúng chiều, chúng quay mặt vào nhau và cho $100 + 400 = 500$ chữ. Khi bị ngược, chúng chỉ cùng một hướng, và giữa chúng không có mảnh nào lớn lên.

*Trả lời.* Cắt B và sao chép phân biệt được R với T. Cắt A thì không.
:::

Phép sao chép cho một vạch với R và không cho gì với T và E. Nhưng "không có gì" cũng đến từ một ống mà việc sao chép đã hỏng. Vì vậy bản gel này cần một làn với một vòng đã biết là đúng, và một làn với nước thay cho vòng. Làn thứ nhất là [[positive-control|đối chứng dương]], và làn thứ hai là [[blank|mẫu trắng]].

Nếu cả hai mồi ngồi trong gene, bạn cũng được một vạch từ DNA rời của gene còn vương trên đĩa. Với một mồi ở bên ngoài, vạch ấy cần có mối nối. Vậy khi đọc một bài báo, hãy hỏi các mồi ngồi ở đâu.

## Vì sao trọn trình tự là lời nói cuối cùng

Trong một ống của phản ứng chuỗi polymerase, một chữ sai ở một phân tử ẩn giữa hàng triệu chữ đúng. Một dòng là con cháu của *một* trong những phân tử ấy. Nếu phân tử đó có một chữ sai, mọi vòng của dòng đều có nó. Dòng làm cho một lỗi hiếm trở thành thuần nhất.

::: example ex:f7-10-one-wrong-letter (Bao nhiêu dòng không có lỗi?)
*Câu hỏi.* Một gene dài 1 200 chữ được sao chép qua 25 lần nhân đôi trước khi được nối. Janice Cline và cộng sự đã đo hai enzyme: Taq mắc $8.0 \times 10^{-6}$ lỗi cho mỗi chữ và mỗi lần nhân đôi, còn Pfu $1.3 \times 10^{-6}$ [@cline1996]. Bao nhiêu phần số dòng không có lỗi?

*Bước 1. Số lỗi trung bình trong một phân tử.* Với Taq: $1200 \times 25 \times 8.0 \times 10^{-6} = 0.24$. Với Pfu: $1200 \times 25 \times 1.3 \times 10^{-6} = 0.039$.

*Bước 2. Phần không có lỗi nào.* Lỗi hiếm và độc lập tuân theo quy tắc $e^{-m}$ với trung bình $m$. Với Taq $e^{-0.24} = 0.79$, và với Pfu $e^{-0.039} = 0.96$.

*Trả lời.* Với Taq, khoảng một phần năm số dòng mang một chữ sai ở đâu đó. Với Pfu thì khoảng một trong 26. Cỡ, cắt và sao chép không cho thấy lỗi nào trong số đó.
:::

Vì vậy phải [[dna-sequencing>|đọc]] cái vòng từng chữ một, ít nhất là trên trọn đoạn chèn và cả hai mối nối. Trong nghiên cứu về đoạn gối, phép sao chép thấy 29 trên 30 vòng là đúng, và phép cắt thấy 18 trên 19. Những vòng được đọc không có lỗi nào [@huang2017clone].

Ngay phép kiểm tra tốt nhất cũng có giới hạn. Nó đọc DNA. Nó không nói rằng protein được làm ra, hay protein ấy hoạt động. Điều đó cần một thí nghiệm, như giờ nóng ở đầu chương này.

## Một tấm bản đồ trên giấy

::: lab lab:f7-10-a-paper-map (Hai nhát cắt nào cho biết chiều?) {kind=home kit=kitchen adult=false hazard=0 minutes=50 days=1 replicates=5 control="dải giấy rỗng, và một vòng mà bạn của bạn biết chiều và nói trước cho bạn" people=none organisms=""}
*Câu hỏi.* Một gene nằm trong một vòng theo một trong hai chiều. Những chỗ cắt nào cho bạn biết chiều nào, và những chỗ nào không bao giờ cho biết?

*Dự đoán của bạn.* Một enzyme cắt vòng một lần và cắt gene một lần ở đúng chính giữa. Nó có cho biết chiều không?

*Bạn cần* giấy kẻ ô, kéo, băng dính, thước kẻ, hai màu, một đồng xu và một người bạn. Mỗi ô đại diện cho 100 chữ.

1. Cắt một dải 30 ô làm vòng và một dải 10 ô làm gene. Vẽ một mũi tên dọc theo gene. Đếm ô từ đầu trái của dải vòng, và từ điểm đầu của gene.
2. Vẽ một vạch cho mỗi chỗ cắt. Trên vòng: P sau 20 ô, Q sau 6 ô và R sau 27 ô. Trên gene: Q sau 5 ô, R sau 2 ô, và S sau 3 ô và sau 7 ô.
3. Khi bạn không nhìn, người bạn tung đồng xu và dán gene vào đầu phải của dải vòng, xuôi nếu ngửa và ngược nếu sấp. Rồi hai đầu còn lại được dán vào nhau, và bạn có một cái vòng.
4. Bạn nói một chữ: P, Q, R hoặc S. Người bạn đếm số ô từ mỗi chỗ có chữ ấy đến chỗ kế tiếp, đi quanh vòng, và chỉ nói cho bạn các độ dài này. Bạn viết "xuôi", "ngược" hoặc "không biết được".
5. Làm như vậy với từng chữ trong bốn chữ. Rồi lặp lại cả trò chơi năm lần, mỗi lần tung đồng xu lại.
6. Các đối chứng: cái vòng rỗng với từng chữ, và một vòng mà bạn được nói trước chiều.

| Chữ | Các mảnh, xuôi | Các mảnh, ngược | Có cho biết chiều không? |
| --- | --- | --- | --- |
| P | | | |
| Q | | | |
| R | | | |
| S | | | |

*Hãy nhìn kết quả.* Với những chữ nào bạn đúng năm lần trên năm? Đoán mò thì cứ $2^5 = 32$ trò chơi mới được như vậy một lần. Hãy viết quy tắc thành một câu.

*Điều gì có thể sai?* Bạn đã đọc các độ dài, hay đã nhìn thấy mũi tên? Người bạn có thể giấu vòng sau một quyển sách. Bản gel cũng kém chính xác hơn cái thước của bạn: hai độ dài nào trong bảng nằm quá gần nhau nên không phân biệt được?

::: safety
Bài thực hành này làm bằng giấy, và cái kéo là mối nguy duy nhất. Hãy khép kéo khi không ai cắt, và đưa kéo cho người khác bằng phía tay cầm.
:::
:::

::: check chk:f7-10-both-primers-inside
Một bài báo viết: "Đoạn chèn được xác nhận bằng PCR với các mồi cho gene." Còn lại mối nghi ngờ nào, và một dòng nào trong phần phương pháp sẽ gạt nó đi?
:::
