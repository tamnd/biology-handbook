---
title: Lời giải
source: content/F5-mathematical-models-in-biology/16-a-model-that-others-can-run/solutions.md
source_hash: "1eef80fd"
translator: agent:f5-ch16
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f5-16-ready
1. Biến trạng thái thay đổi trong khi mô hình chạy. Tham số được đặt trước lúc đầu và giữ nguyên.
2. Ở $N = K/2$. Ở đó tích của $N$ và phần còn trống $1 - N/K$ là lớn nhất.
3. Lôgarit thập phân là 3, vì $10^3 = 1{,}000$. Lôgarit tự nhiên là $3 \times 2.303 = 6.91$.
4. Hình dạng của đường cong sai, không chỉ các con số của nó. May rủi thì xen kẽ, chứ không đến thành từng nhóm dài.
5. Đơn vị của nó, nó được đo trên cái gì và đo thế nào, và nó được viết ra lần đầu ở đâu.
:::

## Tự kiểm

::: answer chk:f5-16-a-wrong-model-that-repeats
Mô hình đã được chạy lại, vì cùng quy tắc và con số cho cùng bức tranh. Nó không đúng: không cơ thể nào lạnh đi mãi mãi, và nó không thể lạnh hơn xung quanh trong thời gian dài. Chạy lại là kiểm tra sự bàn giao. Nó không kiểm tra ý tưởng.
:::

::: answer chk:f5-16-count-the-overlap
Một mô hình có thể thiếu một tham số *và* một giá trị ban đầu, và khi ấy nó bị đếm hai lần. Vì thế ba con số có thể cộng lại lớn hơn 99.
:::

::: answer chk:f5-16-first-difference
Tốc độ, vì lúc đầu và giới hạn đều đúng. Hãy kiểm tra đơn vị, loại lôgarit và dấu thập phân của nó. Rồi kiểm tra bước, vì các bước thẳng dài cũng làm đường đi lên quá chậm.
:::

::: answer chk:f5-16-same-letter
Trong bài báo: $\log_{10} 2 = 0.301$, nên bèo tăng gấp đôi trong $0.301/0.30 = 1.0$ ngày. Với người bạn: $0.693/0.30 = 2.3$ ngày. Người bạn cần $r = 2.303 \times 0.30 = 0.69$ mỗi ngày.
:::

::: answer chk:f5-16-read-the-trace
Người thứ nhất bắt đầu ở 10 xentimét. Người thứ hai lấy 0,0421 làm $r$, quên thừa số 2,303. Người thứ ba gõ 254,5 làm giá trị ban đầu. Một cây bắt đầu ở chiều cao cuối cùng thì không lớn nữa, nên mô hình nằm yên ở 254,5.
:::

::: answer chk:f5-16-empty-cell
Chẳng hạn: 0,2 cho mỗi giờ, mỗi ngày hay mỗi năm? Là tốc độ tỉ lệ với khối lượng, hay là gam mỗi ngày? Năm miligam hay năm gam, có vỏ hay không vỏ? Loài nào, ở nhiệt độ nào? Ai đã đo, hay chỉ là giả định?
:::

::: answer chk:f5-16-half-the-step
Chưa. Các thay đổi là 43 rồi 23 con cá, nên kết quả vẫn còn xê dịch, mỗi lần chừng một nửa lần trước. Lần sau sẽ là khoảng 11 hay 12. Hãy tiếp tục cho đến khi nửa bước không làm đổi các chữ số bạn in ra, hoặc lấy một quy tắc tốt hơn. Kết quả cuối sẽ nằm gần 500.
:::

::: answer chk:f5-16-find-the-state-variable
Hai, `S` và `I`, vì chỉ hai cái này được thay đổi. `b` là tham số. Bạn còn cần quy tắc cho tốc độ thay đổi của từng biến, các đơn vị, và bước hay cách tính. Một giá trị kiểm tra sẽ cho biết bạn làm đúng chưa.
:::

::: answer chk:f5-16-silence
Người bạn đồng ý từ trước, và thế là hơn im lặng. Nhưng người khác có được sửa nó không? Có được bán nó, hay chuyển nó đi không? Có phải nêu tên người bạn không? Một giấy phép quen thuộc trả lời tất cả trong một dòng.
:::

::: answer chk:f5-16-new-number
(a) `1.1`, vì không kết quả nào đổi. (b) `2.0`, vì các chiều cao đổi. (c) Lại là phần sau: `1.1`, hay số tiếp theo còn trống. Mô hình vẫn cho ra những gì nó đã cho.
:::

::: answer chk:f5-16-does-it-pass
Dòng *cách tính*. Quy tắc, lúc đầu và cả hai tham số đều đúng, nếu không thì tốc độ lúc đầu đã khác. Người bạn đã đi các bước thẳng một ngày. Hãy xin nửa bước: giá trị ngày 28 sẽ dịch về phía 94,5.
:::

::: answer chk:f5-16-second-pause
Trong tuần sau ngày 70, cây đi từ 250,9 đến 255,5 xentimét, chỉ thêm 4,6. Vậy cuối cùng đồng hồ làm mất chưa đến 5 xentimét. Chiều cao của từng cây tản ra khoảng 44 xentimét, và một khác biệt như thế sẽ chìm mất.
:::

::: answer chk:f5-16-my-hard-line
(a) Dữ liệu: giun nào, ở phần nào của bãi bùn, vào mùa nào. (b) Không dòng nào khó. Các tham số cùng đơn vị và nhiệt độ cần được cẩn thận nhất. (c) Quyền và dữ liệu: người ta có thể nhận ra những đứa trẻ thật. Hãy dùng một ví dụ với một lớp học bịa ra.
:::

::: answer chk:f5-16-recall
1. Khoảng một nửa (233 trên 455) chạy đúng như đã in, và hơn một phần ba (169) không chạy chút nào.
2. Tham số không có giá trị, thiếu giá trị ban đầu, và các phương trình không ăn khớp với nhau.
3. Nó có nghĩa là cùng quy tắc với cùng con số cho cùng bức tranh. Nó không có nghĩa là mô hình đúng.
4. $r = 2.303 \, K$, vì $10 = \mathrm{e}^{2.303}$.
5. Ở đó mô hình đúng và phần lớn các mô hình sai đều đã đến cùng một giới hạn.
6. Lấy nửa bước và xem kết quả có xê dịch không.
7. Câu hỏi và hình vẽ, quy tắc, các biến trạng thái với lúc đầu của chúng, các tham số, cách tính, các giá trị kiểm tra, quyền và nơi chốn.
8. Khi những người bệnh lây cho ít người hơn số người khỏi: mỗi người bệnh gặp quá ít người còn có thể mắc.
9. Một quần thể nhỏ tăng tỉ lệ với cỡ của nó, và phần còn trống $1 - N/K$ đưa mức tăng về không ở giới hạn.
10. Hai, 4,2 cm. Cây thước không cho hơn thế.
:::

## Bài tập

::: answer exr:f5-16-what-is-missing
1. Các đơn vị, lúc đầu, cách tính cùng bước của nó, chương trình, một giá trị kiểm tra, các trục có con số, nguồn của $r$ và $K$. 2. Giá trị ban đầu và đơn vị của $r$.
:::

::: solution exr:f5-16-what-is-missing
1. $K$ có lẽ đếm số cánh bèo, nhưng bài báo phải nói ra. "Trên máy tính" không nêu quy tắc nào, bước nào, chương trình nào. Hình không dùng để kiểm tra được, vì các trục không có con số.
2. Không có lúc đầu thì không gì chạy được. Nhầm giờ với ngày thì thay đổi tất cả.
:::

::: answer exr:f5-16-day-fifty-six
1. 227,06 xentimét. 2. Giá trị in kiểm tra việc bạn làm; giá trị đo kiểm tra mô hình. 3. 181,9 xentimét, thấp hơn 45.
:::

::: solution exr:f5-16-day-fifty-six
1. $56 - 34.2 = 21.8$ ngày. Số mũ là $-0.0421 \times 21.8 = -0.918$, và $10^{-0.91778} = 0.12084$. Rồi $254.5/1.12084 = 227.06$.
2. Bạn muốn chạy lại đường cong, nên hãy so với 227,01. Khác biệt là 0,05, do các bảng số in sẵn của năm 1919. Các cây cao 228,30, và khác biệt 1,2 này nói về đường cong chứ không nói về bạn.
3. $\mathrm{e}^{-0.918} = 0.399$, và $254.5/1.399 = 181.9$.
:::

::: answer exr:f5-16-shares-of-455
1. 51, 9, 3 và 37 phần trăm. 2. 286 trên 455, tức 63 phần trăm. 3. Trong 99 mô hình, và $99 + 70 = 169$.
:::

::: solution exr:f5-16-shares-of-455
1. $233 + 40 + 13 + 169 = 455$. Các phần là 51,2; 8,8; 2,9 và 37,1 phần trăm.
2. $233 + 40 + 13 = 286$, và $286/455 = 0.629$.
3. Tổng $52 + 44 + 36 = 132$ đếm một mô hình có hai lỗi hai lần, và một mô hình có ba lỗi ba lần. Vậy hãy bớt đi một lần 29 và hai lần 2: $132 - 29 - 4 = 99$. Cùng với 70 mô hình không rõ lí do, ta được 169, đúng như phải thế.
:::

::: answer exr:f5-16-change-the-unit
1. 0,00404 mỗi giờ. 2. 7,15 ngày. 3. 7,15 ngày. Cả hai hằng số mô tả cùng một sự lớn lên.
:::

::: solution exr:f5-16-change-the-unit
1. Trong một giờ cây lớn được một phần 24 mức của một ngày: $0.0969/24 = 0.00404$ mỗi giờ.
2. $0.693/0.0969 = 7.15$ ngày.
3. $0.301/0.0421 = 7.15$ ngày. Con số cho tốc độ phụ thuộc vào loại lôgarit, còn thời gian tăng gấp đôi thì không. Không ai đọc được một thời gian tăng gấp đôi theo hai cách, nên đó là một thứ đáng in ra.
:::

::: answer exr:f5-16-may-i
1. Không, hãy hỏi trước. 2. Được, kèm tên các tác giả và một lời nói rằng bạn đã sửa nó. 3. Được. Dù vậy hãy nêu nguồn. 4. Bạn được sửa và bán nó, nhưng không được giấu mã nguồn.
:::

::: solution exr:f5-16-may-i
1. Không có giấy phép thì quyền sửa và công bố vẫn ở với các tác giả. Hãy viết thư cho họ, và gợi ý một giấy phép.
2. CC BY cho phép sửa và bán. Nó đòi bạn nêu tên các tác giả, giấy phép và chỗ bạn đã sửa.
3. CC0 không có điều kiện nào, nhưng người đọc tiếp theo cần biết nguồn của các con số.
4. Copyleft cho phép bán. Điều kiện của nó là những người nhận bản của bạn cũng nhận được mã nguồn, với cùng điều khoản.
:::

::: answer exr:f5-16-half-the-week
1. 24,19 xentimét. 2. 27,09 xentimét. 3. Các sai số là 7,3 và 4,4 xentimét; nửa bước làm sai số nhỏ đi 1,7 lần. 4. "Bạn đã đi các bước thẳng dài một tuần phải không?"
:::

::: solution exr:f5-16-half-the-week
1. Ở 8,92 tốc độ là 0,834 mỗi ngày, nên ngày 7 có $8.92 + 7 \times 0.834 = 14.76$. Ở đó tốc độ là $0.0969 \times 14.76 \times (1 - 14.76/254.5) = 1.347$, và ngày 14 có $14.76 + 7 \times 1.347 = 24.19$.
2. Bốn tốc độ là 0,834; 1,094; 1,425 và 1,839 xentimét mỗi ngày. Các chiều cao là 11,84; 15,67; 20,65 và 27,09.
3. $31.46 - 24.19 = 7.27$ và $31.46 - 27.09 = 4.37$. Tỉ số là 1,7. Với các bước ngắn nó tiến gần đến 2. Các bước này vẫn còn dài.
4. Con số 24,2 là dấu vết của hai bước dài một tuần.
:::

::: answer exr:f5-16-near-zero
1. Xem lời giải. 2. 0,582 và 1,582. 3. 1,0 thay vì 0,990.
:::

::: solution exr:f5-16-near-zero
1. $f(-z) = \dfrac{-z}{\mathrm{e}^{-z} - 1}$. Nhân $\mathrm{e}^z$ vào trên và dưới: $\dfrac{-z\,\mathrm{e}^z}{1 - \mathrm{e}^z} = \dfrac{z\,\mathrm{e}^z}{\mathrm{e}^z - 1}$. Bây giờ viết $z\,\mathrm{e}^z = z + z(\mathrm{e}^z - 1)$ rồi chia: $f(-z) = f(z) + z$.
2. $f(1) = 1/1.718 = 0.582$. $f(-1) = -1/(0.368 - 1) = 1.582$. Hiệu là 1, đúng bằng $z$.
3. $\mathrm{e}^{0.02} = 1.020$ với ba chữ số thập phân, nên $0.02/0.020 = 1.0$. Giá trị thật là 0,990. Với $-0.02$ máy tính có 0,980 và lại cho $-0.02/(-0.020) = 1.0$. Theo câu 1, hai số phải khác nhau 0,02, mà chúng không khác. Một quy tắc bắt buộc phải đúng là một phép kiểm tra, ngay cả khi bạn không biết giá trị thật.
:::

::: answer exr:f5-16-no-k-on-day-84
1. 0,0385; 0,0327 và 0,0431 mỗi ngày. 2. Chúng tản ra đến một phần ba và không phải là một con số. 3. $H - h$ bằng không, và phân số không có giá trị.
:::

::: solution exr:f5-16-no-k-on-day-84
1. Ngày 14: $\log_{10}(36.36/218.14) = -0.778$, và $-0.778/(14 - 34.2) = 0.0385$. Ngày 28: $\log_{10}(98.10/156.40) = -0.2026$, chia cho $-6.2$ được 0,0327. Ngày 56: $\log_{10}(228.30/26.20) = 0.940$, và $0.940/21.8 = 0.0431$.
2. Số trung bình che đi việc $K$ thay đổi trong mùa hè. Hoặc đường cong không có hình dạng này, hoặc $H$ hay $t_{1/2}$ bị lệch.
3. Vào ngày 84 chiều cao *chính là* 254,50, nên $h/(H - h)$ là 254,50 trên 0. Đường cong đến gần giới hạn của nó mà không chạm tới. Vì thế $H$ phải nằm trên mọi chiều cao đo được.
:::

::: answer exr:f5-16-four-strangers
1. A: tốc độ bị chia cho 2,303. B: bắt đầu ở 10. C: $H$ cũ. D: bước thẳng một ngày. 2. Ngày 28.
:::

::: solution exr:f5-16-four-strangers
1. A quá thấp ngay từ tuần đầu và tụt lại mỗi lúc một xa, nên tốc độ quá nhỏ. B bắt đầu quá thấp, và khoảng cách tính bằng phần trăm thu lại, từ 12 phần trăm vào ngày 7 còn 2 phần trăm vào ngày 56: lúc đầu sai. C đúng vào ngày 7 và tụt lại về sau: giới hạn sai. D hơi thấp ở mọi chỗ, nhiều nhất ở giữa: bước dài.
2. Vào ngày 28 bốn người có 31,3; 86,4; 93,7 và 90,0, và tất cả đều khác 94,5. Vào ngày 7 người C trông có vẻ đúng. Vào ngày 56 khó phân biệt B với C.
:::

::: answer exr:f5-16-values-for-duckweed
1. 5,94 cánh bèo mỗi ngày; 87, 953 và 1 999 cánh bèo. 2. Ngày 5 làm lộ tốc độ sai, và ngày 40 làm lộ $K$ sai. 3. Chẳng hạn tốc độ lúc đầu, ngày 15 và ngày 40.
:::

::: solution exr:f5-16-values-for-duckweed
1. $0.3 \times 20 \times (1 - 20/2000) = 5.94$ cánh bèo mỗi ngày. Ngày 5: $\mathrm{e}^{-1.5} = 0.2231$, và $2000/(1 + 22.09) = 86.6$. Ngày 15: $\mathrm{e}^{-4.5} = 0.01111$, và $2000/2.0998 = 952.5$. Ngày 40: 1 998,8.
2. Với $r = 0.691$, ngày 5 có 484 cánh bèo, nhiều hơn năm lần so với giá trị đúng. Với $K = 2{,}200$, ngày 5 có 86,9, điều không ai nhận ra, và ngày 40 có 2 198.
3. Tốc độ lúc đầu kiểm tra quy tắc và các đơn vị mà không cần chạy gì. Ngày 15 nằm gần nửa giới hạn, nơi đường cong dốc, nên nó nhạy với tốc độ, lúc đầu và bước. Ngày 40 kiểm tra $K$.
:::

::: answer exr:f5-16-one-figure-enough
1. Ủng hộ: đó là quy tắc mà một người kiểm tra được trong thời gian vừa phải. Chống lại: các hình khác có thể hỏng. 2. Có nhiều câu trả lời tốt.
:::

::: solution exr:f5-16-one-figure-enough
1. Một hình cho thấy các phương trình và phần lớn con số đã được hiểu đúng. Nhưng hình hiện ra có thể là hình dễ, còn khẳng định của bài báo có thể dựa vào hình khác.
2. Chẳng hạn: "Một mô hình được tính là chạy lại được khi hình mang khẳng định chính của bài báo hiện ra. Mỗi đường cong của hình phải nằm trong 5 phần trăm quanh đường đã in tại năm thời điểm chọn trước."
:::

::: answer exr:f5-16-a-week-or-an-afternoon
1. Khoảng 10 năm. 2. Khoảng 46 tuần, tức một năm. 3. Khoảng 10. 4. Khoảng 100.
:::

::: solution exr:f5-16-a-week-or-an-afternoon
1. $455/46 = 9.9$ năm.
2. $455 \times 4/40 = 45.5$ tuần.
3. $455/45.5 = 10$. Buổi chiều là phỏng đoán. Nếu tác giả cần hai ngày thì số lần là 2,5, và vẫn rẻ hơn.
4. Mười người lạ cần mười tuần cho một mô hình, hay tác giả của nó cần một buổi chiều: gấp 100 lần.
:::

::: hint exr:f5-16-a-cold-week
Trong câu chuyện đồng hồ, chiều cao cuối cùng được nhân với chiều cao lúc bắt đầu quãng ngừng chia cho chiều cao một tuần sau đó. Với số cây, hãy đặt $44\sqrt{2/n}$ bằng $59/3$ rồi bình phương hai vế.
:::

::: answer exr:f5-16-a-cold-week
1. Không khác gì trong câu chuyện kích thước, 59 xentimét trong câu chuyện đồng hồ. 2. Khoảng 10; hãy lấy thêm vài cây. 3. Từ ngày 14: $36.2/60.6 = 0.597$, nên mất 40 phần trăm của 261, tức 105 xentimét. Từ ngày 56: $228.6/242.7 = 0.942$, mất 15 xentimét. 4. Một cây non trong giá lạnh có thể rụng lá hay chết, và khi ấy không câu chuyện nào được thử. Hoặc có lẽ đồng hồ còn chưa chạy, và cả hai câu chuyện đều giả định $r$ sau đợt lạnh vẫn như cũ. 5. Trạng thái của nụ hoa, ở cả hai nhóm, vào mỗi ngày đo. Nếu nụ hoa cũng chờ, thì đồng hồ đã dừng cùng với thân cây.
:::

::: hint exr:f5-16-another-pair
Tốc độ thay đổi của $\mathrm{e}^{-u}$ theo thời gian là $-\mathrm{e}^{-u}$ nhân $\mathrm{d}u/\mathrm{d}t$. Với câu 3, hãy lấy lôgarit tự nhiên của $h/H = \mathrm{e}^{-u}$.
:::

::: answer exr:f5-16-another-pair
1. $\mathrm{d}u/\mathrm{d}t = -c\,\mathrm{e}^{-c(t-m)} = -c\,u$, và $\mathrm{d}h/\mathrm{d}t = -h \, \mathrm{d}u/\mathrm{d}t = c\,u\,h$. 2. $\mathrm{d}h/\mathrm{d}t = c\,\mathrm{e}^{-c(t-m)}\,h$: đồng hồ. 3. $\ln(h/H) = -u$, nên $u = \ln(H/h)$ và $\mathrm{d}h/\mathrm{d}t = c\,h\,\ln(H/h)$: kích thước. Kiểm tra: ở $h = H$ mức lớn lên bằng không. 4. Kích thước: 275,9 xentimét. Đồng hồ: $275.9 \times 139.8/173.2 = 222.7$ xentimét, ít hơn 53. 5. Không chỉ đường cong logistic mới kể được thành hai câu chuyện. Với bất kì đường nào đi lên về phía giới hạn của nó, mỗi thời điểm có một chiều cao, nên cái phanh viết được theo cái nào cũng xong. Đường cong không nói câu chuyện nào là thật.
:::

::: hint exr:f5-16-hand-over-your-own
Để chọn giá trị kiểm tra, hãy cố ý mắc từng lỗi trong ba lỗi: một tốc độ tính cho đơn vị thời gian khác, một lúc đầu lệch 10 phần trăm, một bước dài gấp mười.
:::

::: answer exr:f5-16-hand-over-your-own
Không có một đáp án duy nhất. Một tờ giấy tốt để người kia đạt đến các giá trị kiểm tra của bạn mà bạn không phải nói lời nào. Nếu họ hỏi một đơn vị hay một giá trị ban đầu, tờ giấy đã có một ô trống. Tờ giấy đã sửa mang số `1.1` khi các kết quả giữ nguyên, và `2.0` khi một tham số đã đổi.
:::
