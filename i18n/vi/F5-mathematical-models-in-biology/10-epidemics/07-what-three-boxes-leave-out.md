---
title: Ba chiếc ô bỏ qua những gì
source: content/F5-mathematical-models-in-biology/10-epidemics/07-what-three-boxes-leave-out.md
source_hash: "e9254af6"
translator: agent:f5-ch10
reviewed_by: ""
---

Trong sổ ghi chép của các bác sĩ Anh, bệnh sởi có một nhịp điệu. Một năm nhiều ca, một năm ít ca, rồi lại một năm nhiều ca. Năm 1959 có 540 000 ca được báo cáo, năm 1960 có 159 000, năm 1961 có 764 000. Hãy tìm nhịp điệu ấy trong @fig:f5-10-measles-waves.

::: figure fig:f5-10-measles-waves {fig=f5-10-measles-waves width=1 alt="Các chấm cho số ca sởi được báo cáo mỗi năm ở Anh và xứ Wales từ năm 1940 đến năm 2000, tính bằng nghìn. Từ 1950 đến 1967, năm cao và năm thấp luân phiên nhau, giữa 147 và 764. Một vạch đánh dấu vaccine năm 1968. Sau đó các chấm nằm giữa 42 và 307 và thấp dần theo năm. Vạch thứ hai đánh dấu vaccine MMR năm 1988. Từ 1989 trở đi mọi chấm đều nằm dưới 27."}
Bệnh sởi ở Anh và xứ Wales, số ca báo cáo mỗi năm [@ukhsameasles]. Một ca báo cáo là nhận định của một bác sĩ, không phải một xét nghiệm, và rất nhiều ca chưa bao giờ được báo cáo. Hãy đi theo các chấm của những năm 1950: năm lẻ lên, năm chẵn xuống.
:::

Mô hình của ta không làm được điều này. Trong ba chiếc ô, một đợt dịch tới một lần rồi hết, vì không có gì làm đầy lại ô $S$. Ở một đất nước thì có. Trẻ em ra đời, và em nào cũng bắt đầu trong $S$. Sau một đợt dịch lớn, $S$ nằm thấp hẳn dưới ngưỡng, và bệnh sởi gần như biến mất. Trẻ mới sinh làm đầy dần chiếc ô, suốt một năm và hơn nữa, cho tới khi $S$ lại vượt ngưỡng. Khi ấy con sóng kế tiếp tới. Nhịp điệu còn cần hai điều nữa. Trường học gom trẻ em lại trong học kì và cho các em tản ra vào kì nghỉ, và điều này giữ cho sự lên xuống tiếp diễn [@keeling1997]. Số trẻ sinh ra định nhịp: nhiều trẻ hơn có thể biến nhịp hai năm thành nhịp một năm, còn tiêm chủng, vốn có tác dụng như ít trẻ sinh ra hơn, làm vỡ nhịp ấy [@earn2000].

Vậy thêm một mũi tên, trẻ sinh ra đi vào $S$, và cho một tốc độ thay đổi theo mùa, thì ba chiếc ô bắt đầu hát theo nhịp hai năm. Số liệu cho thấy một quy luật, và bạn hỏi giả định nào đang cấm nó. Một mô hình tốt lên bằng cách ấy.

## Danh sách chuột và hổ

Chương 1, Mô hình dùng để làm gì, hỏi về mỗi giả định sai xem nó là chuột hay là hổ: đủ nhỏ để sống chung, hay không. Câu trả lời tuỳ vào câu hỏi.

| Mô hình giả định | Trong đợt dịch thật | Điều đó làm đổi gì |
| --- | --- | --- |
| Ai cũng gặp mọi người | Người ta gặp gia đình, lớp học và hàng xóm | Thường thì bệnh tới ít người hơn; nơi ít miễn dịch vẫn có thể có dịch |
| Nhiễm rồi là lây ngay | Trước đó có một giai đoạn thầm lặng | Con sóng tới muộn hơn và lên chậm hơn; quy mô cuối cùng vẫn thế [@ma2006] |
| Mỗi ngày một phần cố định khỏi | Phần lớn người bệnh ốm lâu gần bằng nhau | Hình dạng đường cong; quy mô cuối cùng vẫn thế [@ma2006] |
| Không ai đổi việc mình làm | Người bệnh ở nhà, người khác tránh xa | $\beta$ giảm trong đợt dịch |
| Người đã khỏi an toàn mãi | Sự che chở phai dần, hoặc mầm bệnh thay đổi | Bệnh có thể trở lại hoặc ở lại |
| Không ai được sinh ra | Trẻ mới sinh làm đầy lại $S$ | Các con sóng trở lại, như với bệnh sởi |
| Các con số đi theo số trung bình | Một ca là một con người, gặp may hoặc rủi | Một khởi đầu nhỏ có thể tình cờ tắt đi |

Hàng cuối dễ thử bằng một đồng xu. Một đợt dịch bắt đầu với *một* người bệnh, và một người thì không phải là số trung bình. Người ấy có thể khỏi trước khi truyền bệnh cho ai. Một chương trình nhỏ, viết cho chương này, đã chơi phần mở đầu của một đợt dịch 4 000 lần, với $R_0 = 2$, một người bệnh và sự may rủi ở mỗi bước. Trong khoảng một nửa số ván, bệnh tắt sau vài ca. Phương trình chỉ biết số trung bình, nên lần nào nó cũng thấy một đợt dịch. Chương 12, Những con số nhỏ, kể một chương trình như thế hoạt động ra sao, và @exr:f5-10-luck cho bạn xác suất chính xác.

::: check chk:f5-10-mouse-or-tiger
Bạn muốn biết quy mô cuối cùng của một đợt dịch trong một ngôi trường. Hãy lấy hai hàng của bảng và nói xem với câu hỏi này, mỗi hàng là chuột hay là hổ.
:::
