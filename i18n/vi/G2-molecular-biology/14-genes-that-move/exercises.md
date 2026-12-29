---
title: Bài tập
source: content/G2-molecular-biology/14-genes-that-move/exercises.md
source_hash: "557d57db"
translator: agent:g2-ch14
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ. Bài nào dùng số đặt ra thì có nói rõ.

::: exercise exr:g2-14-which-kernel {level=1 kind=context}
Nội nhũ có một nhiễm sắc thể 9 mang *I*, *Bz*, *Wx* theo thứ tự này với tâm động ở bên phải, còn các nhiễm sắc thể kia mang *C*, *bz*, *wx*. Hãy nói một mảng trông thế nào, về màu và trong phép thử iodine, khi vai nhiễm sắc thể gãy

1. giữa *Wx* và tâm động;
2. giữa *Bz* và *Wx*;
3. giữa *I* và *Bz*;
4. giữa *I* và đầu tự do của vai.
:::

::: exercise exr:g2-14-spot-size {level=1 kind=computation}
Mọi tế bào của một lớp phân chia cùng nhịp. Một đốm có 32 tế bào, đốm khác có 512.

1. Mỗi đốm bắt đầu trước lúc cuối bao nhiêu lần phân chia?
2. Một cây nhận thêm liều Ac thứ hai, và các đốm của nó bắt đầu muộn hơn trước ba lần phân chia. Số tế bào trong một đốm thay đổi bao nhiêu lần?
:::

::: exercise exr:g2-14-find-duplication {level=1 kind=data}
Trong một trình tự đặt ra, một yếu tố đứng giữa hai vạch. Chỉ hai đầu của nó được in.

`5'-GATTCGAACCTGAC | CAGTTGCCA ... TGGCAACTG | CCTGACTTAGGC-3'`

1. Những chữ cái nào là đoạn lặp vị trí đích?
2. Chỗ này đọc thế nào trước khi yếu tố tới?
3. Hãy chỉ ra rằng hai đầu của yếu tố là đoạn lặp đảo ngược.
:::

::: exercise exr:g2-14-cdna-by-hand {level=1 kind=computation}
Một đoạn RNA đọc là 5'-GCAUUCGAAUCC-3'.

1. Viết mạch DNA thứ nhất mà enzyme phiên mã ngược tạo trên nó, từ 5' tới 3'.
2. Viết mạch thứ hai, từ 5' tới 3'.
3. Enzyme sao đầu nào của RNA trước?
:::

::: exercise exr:g2-14-counts-of-1953 {level=2 kind=data}
Ở một cây, Ds nằm trong gene tạo màu *A1*. Sát bên nó là một gene cho hạt đầy, dạng lặn của gene này làm hạt teo lại. Nhiễm sắc thể kia của cặp có một *a1* im lặng, không bao giờ hồi phục, cùng với dạng hạt teo. Cây có một Ac trên một nhiễm sắc thể khác. McClintock lai nó với những cây không có Ac, mang *a1* im lặng trên cả hai nhiễm sắc thể, với dạng hạt đầy trên một chiếc và dạng hạt teo trên chiếc kia. Thu được 225 hạt có đốm và đầy, 438 hạt nhạt màu và đầy, và 212 hạt nhạt màu và teo [@mcclintock1953]. (Ở đây bỏ qua mười ba hạt có màu toàn bộ.)

1. Giải thích vì sao ta chờ đợi tỉ lệ $1:2:1$. Hãy coi như giữa hai gene không có trao đổi chéo.
2. Tính các số chờ đợi và khi bình phương. Với hai bậc tự do, giá trị trên 5,99 do ngẫu nhiên xuất hiện trong 5 phần trăm trường hợp. Bạn nói gì?
3. Tỉ lệ sẽ là bao nhiêu nếu Ac nằm trên cùng nhiễm sắc thể với Ds, sát bên nó?
:::

::: exercise exr:g2-14-reading-frame {level=2 kind=context}
Một yếu tố có đoạn lặp tám chữ cái rời khỏi một gene ba lần, trong ba tế bào. Sau đó phần mã hoá của gene dài hơn trước lúc yếu tố rơi vào lần lượt 8, 7 và 6 chữ cái.

1. Ở tế bào nào protein có thể làm việc trở lại? Vì sao lại nói "có thể"?
2. Lấy trình tự 5'-CCG CAG CTC ATG GAG ATG GTG GAG-3' của gene *Wx*. Chèn đoạn lặp đầy đủ vào, sao cho CATGGAGA đứng hai lần liền nhau, rồi đọc tiếp theo nhóm ba. Bạn được những amino acid hoặc codon dừng nào? Hãy dùng bảng mã di truyền.
3. Vì sao một yếu tố nằm trong intron thường không để lại dấu vết trong protein?
:::

::: exercise exr:g2-14-three-tubes {level=2 kind=data}
Một sinh viên nhận ba mẫu từ một virus. Không ai biết gene của nó là DNA hay RNA. Bảng cho số đếm của một nhãn phóng xạ trong DNA dài sau 30 phút. Các con số là số đặt ra.

| Ống | Số đếm mỗi phút |
| --- | --- |
| Virus đã mở, bốn đơn vị cấu tạo của DNA | 8 200 |
| Như trên, thêm ribonuclease trước | 7 900 |
| Như trên, thêm deoxyribonuclease trước, rồi loại bỏ enzyme này | 310 |
| Không có virus | 290 |

1. Số đếm nền là bao nhiêu? Hãy trừ nó đi.
2. Enzyme dùng khuôn nào?
3. Một bạn cùng lớp nói: "Hạt virus tạo ra DNA, vậy đây là một retrovirus." Hãy trả lời.
:::

::: exercise exr:g2-14-intron-logic {level=2 kind=context}
Bạn đánh dấu một yếu tố bằng một intron và xem mười bản mới. Mọi con số đều là số đặt ra.

1. Cả mười đều đã mất intron. Bạn kết luận gì?
2. Sáu bản đã mất và bốn bản vẫn còn. Hãy đưa ra hai cách giải thích.
3. Ở cả mười bản, intron đã mất, và ba chữ cái của exon bên cạnh cũng mất. Điều gì làm bạn băn khoăn?
:::

::: exercise exr:g2-14-one-in-seventeen {level=2 kind=computation}
Trong 437 ca sinh người ta tìm thấy 26 lần chèn mới [@feusier2019].

1. Bạn chờ đợi bao nhiêu trong 2 000 ca sinh?
2. Hãy coi các lần chèn rơi ngẫu nhiên vào các ca sinh, với cùng số trung bình cho mỗi ca. Xác suất để một đứa trẻ không có lần chèn nào là bao nhiêu?
3. Hãy coi 1,2 phần trăm hệ gene mã hoá protein. Nếu các yếu tố rơi vào mọi nơi với xác suất như nhau, bao nhiêu ca sinh thì có một lần rơi vào phần mã hoá? Vì sao không biết được con số thật từ dữ liệu như thế?
:::

::: exercise exr:g2-14-age-of-copies {level=2 kind=computation}
Hãy dùng $2.2 \times 10^{-9}$ thay đổi cho mỗi chữ cái trong một năm.

1. Các bản của một họ Alu khác bản gốc ở 6,6 phần trăm chữ cái. Họ này bao nhiêu tuổi?
2. Người ta so hai bản của một họ với nhau và thấy chúng khác nhau 6,6 phần trăm. Chúng bao nhiêu tuổi? Vì sao câu trả lời không giống câu trên?
3. Một họ khác có độ khác biệt 35 phần trăm. Vì sao bạn không tin đồng hồ này với họ ấy?
:::

::: exercise exr:g2-14-copy-growth {level=2 kind=derivation}
Một hệ gene có $n_0$ bản của một yếu tố. Trong mỗi thế hệ, một bản tạo ra một bản mới với xác suất $u$, và bị mất với xác suất $v$. Cả hai đều nhỏ.

1. Chứng tỏ rằng sau $t$ thế hệ số trung bình là $n_t = n_0(1+u-v)^t$.
2. Điều gì xảy ra nếu $u = v$? Và nếu $u$ nhỏ hơn $v$ một chút?
3. Lấy $u = 10^{-4}$, $v = 0$ và $n_0 = 10$. Sau bao nhiêu thế hệ thì trung bình có 20 bản?
4. Hãy nêu một điều mà công thức này bỏ qua.
:::

::: exercise exr:g2-14-letter-to-a-doubter {level=3 kind=context}
Bây giờ là năm 1951. Bạn đã ngồi nghe bài nói của McClintock, và một người bạn làm việc với vi khuẩn viết cho bạn: "Hạt có đốm chẳng phải là trường hợp một gene hay đột biến sao? Cần gì câu chuyện những đoạn di chuyển này?" Hãy trả lời bằng một bức thư 300 chữ. Chỉ dùng những gì khi ấy đã biết. Hãy đưa ra hai quan sát mà một gene hay đột biến không giải thích được, và nêu một điểm mà bạn của bạn nghi ngờ là đúng.
:::

::: exercise exr:g2-14-design-a-test {level=3 kind=context}
Ở một con ruồi người ta tìm thấy một yếu tố chưa rõ tính nết. Nó có một gene mà chưa ai đọc. Hãy lập kế hoạch trên giấy cho một phép thử xem nó di chuyển dưới dạng DNA hay qua RNA. Hãy viết ra hai điều tiên đoán, đối chứng, số bản mới bạn sẽ xem, và một kết quả sẽ để ngỏ câu hỏi. Không thực hiện thí nghiệm nào.
:::

::: exercise exr:g2-14-your-own-chart {level=3 kind=data}
Hãy chọn năm loài mà có một bài báo cho kích thước hệ gene và tỉ lệ các yếu tố vận động. Vẽ số triệu cặp base đến từ các yếu tố vận động theo kích thước hệ gene. Phần còn lại của hệ gene có tăng theo cùng cách không? Với mỗi con số, hãy ghi nó đã được đếm thế nào, và nói chỗ nào sự so sánh không công bằng.
:::
