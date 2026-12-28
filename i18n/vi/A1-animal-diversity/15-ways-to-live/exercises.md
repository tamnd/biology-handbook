---
title: Bài tập
source: content/A1-animal-diversity/15-ways-to-live/exercises.md
source_hash: "9cd0d3a7"
translator: agent:a1-ch15
reviewed_by: ""
---

Trước hết hãy làm trên giấy. Khi các con số là bịa ra, đề bài sẽ nói rõ. Các câu trả lời ở trong phần lời giải.

::: exercise exr:a1-15-branch-or-life {level=1 kind=context}
Với mỗi dòng, hãy nói nó cho bạn biết nhánh của một con vật, cách sống của nó, hay cả hai. Rồi gọi tên nhánh hoặc cách sống ấy.

1. "Nó có loại ấu trùng với một đai lông ở phía trước miệng."
2. "Suốt đời trưởng thành nó hút máu của một con cá."
3. "Ấu trùng của nó là một cypris."
4. "Nó có cơ thể mỏng, dẹt và đầy tảo."
5. "Mọi thành viên của nó chung một ruột và đều từ một quả trứng mà ra."
:::

::: exercise exr:a1-15-from-few-to-many {level=1 kind=computation}
Một con *Symsagittifera* trưởng thành chứa khoảng 40 000 tế bào tảo [@bailly2014]. Cho một con giun non bắt đầu với 40 tế bào. Con số này là bịa ra.

1. Số tảo phải tăng lên bao nhiêu lần?
2. Đó là bao nhiêu vòng phân chia, nếu mỗi vòng nhân đôi số tế bào? ($2^{10}$ là khoảng 1 000.)
3. Con giun đầy tảo sau 15 ngày. Một vòng kéo dài bao lâu?
:::

::: exercise exr:a1-15-needle-in-time {level=1 kind=data}
Các con số này lấy từ phim về ấu trùng *Sacculina* trên da một con cua [@hoeg2012].

| Bước | Thời gian |
| --- | --- |
| cái kim sẵn sàng | 48 đến 56 giờ sau khi ấu trùng đậu |
| cái kim xuyên qua da | sau 57 đến 65 giờ |
| cái kim ở lại trong da | khoảng 10 phút |
| cơ thể đi qua kim | 10 đến 30 giây |

1. Việc tiêm xảy ra giữa ngày thứ mấy và ngày thứ mấy sau khi đậu?
2. Việc đi qua kim chiếm phần nào của mười phút ấy, ít nhất và nhiều nhất?
3. Con cua có thể dùng chân chải da mình. Vật kí sinh gặp nguy hiểm lớn nhất trong khoảng thời gian nào, và vì sao?
:::

::: exercise exr:a1-15-summer-or-winter {level=1 kind=computation}
Ấu trùng của giun ống vôi ở trong nước 2 đến 3 tuần vào mùa hè và khoảng 2 tháng vào mùa đông [@marlintubeworm]. Hãy lấy 20 và 60 ngày, một dòng chảy \qty{0.05}{m/s}, và mỗi ngày mất 10 trong 100 ấu trùng. Lượng mất đi là bịa ra.

1. Nước có thể mang một ấu trùng đi bao xa vào mùa hè, và bao xa vào mùa đông?
2. Tỉ lệ ấu trùng còn sống lúc cuối là bao nhiêu, vào mùa hè và vào mùa đông?
3. Thời gian dài hơn đem lại gì, và tốn gì?
:::

::: exercise exr:a1-15-snails-tell-of-birds {level=1 kind=data}
Một đầm lầy mặn ở California được phục hồi. Một nhóm nghiên cứu đếm những con ốc sừng có sán trước công việc ấy và sáu năm sau đó [@huspeni2004]. Các chỗ đối chứng nằm trong cùng đầm lầy và được để nguyên.

| | Ốc có sán, trước | Ốc có sán, sau | Số loài sán, trước | Số loài sán, sau |
| --- | --- | --- | --- | --- |
| các chỗ được phục hồi | 12% | 43% | 4,5 | 9 |
| các chỗ đối chứng | 28% | 26% | 7 | 7,8 |

1. Mỗi loại chỗ đã thay đổi thế nào?
2. Các chỗ đối chứng loại trừ điều gì?
3. Một người khách nói: "Số ốc bệnh đã tăng hơn ba lần, vậy công việc này đã làm hại đầm lầy." Hãy trả lời trong hai câu.
:::

::: exercise exr:a1-15-is-it-one-animal {level=2 kind=context}
Hãy đưa mỗi trường hợp qua ba phép kiểm tra của @cmp:a1-15-part-and-whole. Rồi nói bạn sẽ đếm gì, và vì sao.

1. Một cặp sinh đôi cùng trứng.
2. Một tập đoàn san hô bị bão làm vỡ thành hai mảnh còn sống, cách nhau \qty{3}{m}.
3. Hai tập đoàn *Botryllus* không từ một quả trứng mà ra và đã nối vào nhau.
4. Một cây dâu tây với năm cây con trên những nhánh bò còn xanh.
:::

::: exercise exr:a1-15-who-joins {level=2 kind=computation}
Ở *Botryllus*, hai tập đoàn nối vào nhau nếu chúng có chung ít nhất một allele ở một vị trí trong hệ gene. Một bố mẹ có allele A và B, bên kia có A và C.

1. Có bốn loại con nào, và mỗi loại xuất hiện với tần suất bao nhiêu?
2. Lấy ngẫu nhiên hai con. Những cặp loại nào gạt nhau ra? Điều này xảy ra với khả năng bao nhiêu?
3. Hãy so với @ex:a1-15-sisters. Vì sao những chị em này nối vào nhau nhiều hơn?
4. Trong một bến cảng, một tập đoàn là tổ tiên của mọi tập đoàn khác. Bạn chờ đợi điều gì khi hai tập đoàn gặp nhau ở đó?
:::

::: exercise exr:a1-15-two-teams-one-question {level=2 kind=data}
Một con sên biển có sống bằng ánh sáng mà các lục lạp lấy cắp của nó bắt được không? Một nhóm giữ *Elysia viridis* nhịn đói 24 ngày ngoài sáng và trong tối. Những con ngoài sáng nặng hơn vào lúc cuối [@cartaxana2017]. Một nhóm khác bỏ đói hai loài khác, ở đây gọi là sên T và sên P. Chúng sụt cân và sống trong tối lâu gần bằng ngoài sáng [@christa2014].

1. Hãy nêu hai lí do vì sao cả hai nhóm đều có thể đúng.
2. Trong nghiên cứu thứ hai, mỗi cách xử lí có hai con sên P. Điều này có nghĩa gì với câu "không có khác biệt"?
3. Nhóm thứ nhất cũng giữ những con sên được ăn rong biển. Những con vật này cho biết gì?
4. Hãy lên kế hoạch cho một phép thử có thể đưa hai câu trả lời lại với nhau.
:::

::: exercise exr:a1-15-twenty-in-a-tank {level=2 kind=data}
Trong một phép thử giống như phép thử với cá killi, có 24 bể, mỗi bể 20 con cá, và bốn cách xử lí. Việc bốc thăm quyết định cách xử lí của từng bể.

1. Mỗi cách xử lí có bao nhiêu bể và bao nhiêu con cá?
2. Một người bạn nói: "Mỗi cách xử lí có 120 con cá, nên may rủi gần như không có vai trò gì." Sai ở đâu? Ở đây đơn vị là gì?
3. Ở một bể, máy bơm kêu ù ù, và mọi con cá trong đó đều bồn chồn. Điều này sẽ làm gì với kết quả nếu mỗi cách xử lí chỉ có một bể, và nó làm gì khi có sáu bể?
4. Những người đếm không biết cách xử lí. Điều này ngăn được sai lầm nào?
:::

::: exercise exr:a1-15-a-bay-of-young-clams {level=2 kind=estimation}
Một cái vịnh có đáy rộng \qty{1000000}{m^2} và sâu \qty{5}{m}. Trên mỗi mét vuông có bốn con trai vòi dài, và một nửa là con cái. Mỗi con cái đẻ một triệu trứng trong cùng một ngày. Các con số là bịa ra.

1. Có bao nhiêu trứng vào nước?
2. Như thế là bao nhiêu trứng trong một lít nước của vịnh? (Một mét khối là 1 000 lít.)
3. Trong một cái vịnh thật bạn sẽ thấy ít ấu trùng hơn nhiều trong một lít. Hãy nêu ba lí do.
4. Mỗi ngày mất 10 trong 100 ấu trùng. Sau 20 ngày còn lại bao nhiêu trong một lít?
:::

::: exercise exr:a1-15-count-on-a-tree {level=2 kind=derivation}
Một chi có tám loài, từ A đến H. Cái cây viết bằng dấu ngoặc là ((A,B),(C,D)),((E,F),(G,H)). Các loài A, B, E và G là vật kí sinh, những loài còn lại sống tự do.

1. Hãy vẽ cái cây và đánh dấu các vật kí sinh.
2. Bạn cần ít nhất bao nhiêu nguồn gốc, nếu không vật kí sinh nào trở lại sống tự do?
3. Hãy kể một lịch sử thứ hai với một nguồn gốc. Nó cần bao nhiêu lần trở lại đời sống tự do?
4. Bạn ưu tiên lịch sử nào? Bạn phải biết điều gì về vật kí sinh thì mới đổi ý?
:::

::: exercise exr:a1-15-stones-for-a-worm {level=2 kind=context}
Ấu trùng của giun ống vôi có đậu bên cạnh những con trưởng thành cùng loài không? Hãy lên kế hoạch cho một phép thử trên giấy. Bạn không được làm đau con vật nào, và bạn không phải thực hiện nó.

1. Bạn đưa ra những hòn đá nào, và đối chứng là gì?
2. Làm sao bạn phân biệt cái chạm vào một con giun với một mùi trong nước?
3. Ấu trùng thích chỗ tối, và bể của bạn có cửa sổ ở một phía. Bạn làm gì?
4. Kết quả nào sẽ nghiêng về phía cái chạm?
:::

::: exercise exr:a1-15-large-or-small-eggs {level=3 kind=derivation}
Một mô hình về con mẹ. Nó có lượng thức ăn $M$ cho tất cả trứng của mình. Mỗi trứng nhận phần $m$. Một ấu trùng từ trứng lớn hơn cần ít thời gian trong nước hơn, $T = c/m$. Trong số ấu trùng ở trong nước, tỉ lệ $e^{-kt}$ còn sống sau thời gian $t$.

1. Nó đẻ bao nhiêu trứng, và bao nhiêu ấu trùng sống được đến khi đậu xuống?
2. Hãy chứng tỏ rằng số này lớn nhất khi $m = kc$.
3. Cho $k = 0.1$ mỗi ngày và $c = 60$ ngày nhân micrôgam. Giá trị $m$ nào là tốt nhất, và ấu trùng bơi bao lâu?
4. Mô hình nói gì về một vùng biển có nhiều kẻ thù hơn? Hãy nêu một điều mà mô hình bỏ qua.
:::

::: exercise exr:a1-15-where-the-copies-pay {level=3 kind=derivation}
Hãy lấy các khả năng bịa ra của @ex:a1-15-chance-of-the-round-trip: trứng đến ốc $p_1 = 0.001$, ốc đến cá $p_2 = 0.01$, cá đến chim $p_3 = 0.1$, và $c$ bản sao trong ốc.

1. Một con sán trưởng thành phải đẻ bao nhiêu trứng trong đời để trung bình có một con sán trưởng thành nối tiếp nó? Hãy viết công thức, rồi thay $c = 10000$ vào.
2. Cho con sán làm con cá thay đổi, đến mức chim bắt được cá nhiều gấp đôi. Số trứng trở thành bao nhiêu?
3. Khả năng để một quả trứng để lại ít nhất một con sán trưởng thành là bao nhiêu? Dùng $(1 - x)^n \approx e^{-nx}$ khi $x$ nhỏ.
4. Số sán trưởng thành trung bình từ một quả trứng là 0,01, còn khả năng ở câu 3 nhỏ hơn nhiều. Hai điều này khớp với nhau thế nào?
:::

::: exercise exr:a1-15-gain-and-loss {level=3 kind=derivation}
Sáu nhóm có cái cây (A,B),(C,(D,(E,F))). A, D và E có trochophore, còn B, C và F không có. Mỗi lần có thêm ấu trùng tốn $g$ điểm, và mỗi lần mất nó tốn $l$ điểm.

1. Hãy viết ra giá phải trả nếu tổ tiên chung của cả sáu nhóm đã có thêm ấu trùng ấy.
2. Hãy viết ra giá của một lịch sử không có lần mất nào.
3. Hãy tìm một lịch sử có hai lần thêm và một lần mất.
4. Với giá trị $g/l$ nào thì lịch sử thứ nhất rẻ nhất? Điều này nói gì về cuộc tranh luận ở @sec:the-same-swimmer-twice?
:::

::: exercise exr:a1-15-judge-the-headline {level=3 kind=context}
Một trang web viết: "Cá xác sống! Các nhà khoa học chứng minh rằng một vật kí sinh khôn ngoan chiếm quyền điều khiển bộ não và lái nạn nhân vào mỏ một con diệc."

1. Hãy tìm bốn chỗ sai.
2. Hãy nói năm 2023 người ta đã đo gì, trên loài nào, và với những đối chứng nào.
3. Hãy viết một tiêu đề và hai câu mà bạn có thể bảo vệ.
4. Phép thử nào vẫn còn thiếu, và đối chứng của nó sẽ là gì?
:::
