---
title: Lời giải
source: content/F6-programming-for-biologists/13-speed/solutions.md
source_hash: "dd2c0e13"
translator: agent:f6-ch13
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f6-13-ready
1. `ACA`, tức các chữ cái 4, 5 và 6, đếm từ 0.
2. Map có hàng cho từ này hay không.
3. `TGTAATC`. Một đoạn đọc có thể đến từ mạch này hoặc mạch kia, mà tệp của hệ gene chỉ giữ một mạch.
4. Bằng những đáp số đã biết của các trường hợp nhỏ bạn làm bằng tay, và bằng những quy tắc phải đúng với mọi đầu vào.
5. Trung bình và độ lệch chuẩn, hoặc trung vị và khoảng.
:::

## Tự kiểm

::: answer chk:f6-13-by-hand
Ba phép so, và vị trí 0. Từ khớp ngay, và hàm trả về vị trí đầu tiên. Nó không đi tới vị trí thứ hai ở 7.
:::

::: answer chk:f6-13-four-rounds
$200 \times 199/2 = 19{,}900$, và $400 \times 399/2 = 79{,}800$. Số chim gấp đôi, công việc gấp khoảng bốn.
:::

::: answer chk:f6-13-which-shape
Tìm đoạn dài nhất cần đi dọc một lần, nên số bước tăng như $n$. Tìm hai đoạn giống nhau nhất thì phương pháp giản dị phải so mọi cặp, nên số bước tăng như $n^2$.
:::

::: answer chk:f6-13-price-of-order
Không. Để lập bảng, bạn vừa đi dọc hệ gene một lần vừa cất từng từ. Với một câu hỏi, đi dọc mà không có bảng thì ít việc hơn.
:::

::: answer chk:f6-13-largest-saving
Khi so nhanh hơn: 5 + 8 + 15 = 28 s. Khi đọc nhanh hơn: 0,5 + 80 + 15 = 95,5 s.
:::

::: answer chk:f6-13-share-the-work
Mỗi người giữ đoạn dài nhất trong phần của mình. Cuối cùng, một chỗ nhận năm đoạn đọc và lấy đoạn dài nhất trong số đó.
:::

::: answer chk:f6-13-hands-limit
6 + 54/6 = 15 phút. Dù có bao nhiêu người làm, thời gian không xuống dưới 6 phút.
:::

::: answer chk:f6-13-does-it-pay
Mỗi tuần bạn bớt được 30 phút, nên sau 16 tuần thì lấy lại được 8 giờ. Nếu bạn chỉ cho chương trình bắt đầu rồi đi làm việc khác, bạn gần như không tiết kiệm được chút thời gian nào của mình, và có thể không bao giờ hoà vốn.
:::

## Nhớ lại

::: answer chk:f6-13-recall
1. Thứ tự ấy không cố định và có thể khác đi từ lần đi dọc này sang lần khác.
2. Bạn biết nó bằng một cách khác: tính tay, một giá trị đã công bố, hoặc một quy tắc. Nó không đến từ chính chương trình.
3. Xác suất chữ cái ấy sai là 1 trên 100.
4. Vì chỉ tệp gốc cho thấy những gì đã được đo, và từ nó có thể lặp lại mọi bước.
5. Nó cho cùng một dãy số ngẫu nhiên, nên người đọc nhận được cùng một kết quả.
6. Gấp bốn lần.
7. Một trăm thứ đầu có thể có chung một điều gì đó, chẳng hạn nơi chốn hay thời gian. Mẫu ngẫu nhiên cho mỗi thứ cùng một cơ hội.
:::

## Bài tập

::: answer exr:f6-13-slide-by-hand
18 phép so, và vị trí 5.
:::

::: solution exr:f6-13-slide-by-hand
Ở các vị trí 0 đến 4, từ khớp hai chữ cái rồi hỏng ở chữ thứ ba, nên mỗi vị trí tốn 3 phép so. Ở vị trí 5, cả ba chữ đều khớp. Vậy là 6 × 3 = 18. Trong một hệ gene có các chữ cái lẫn lộn, phần lớn vị trí hỏng ngay ở chữ đầu. Ở đây mỗi vị trí hỏng muộn hết mức có thể.
:::

::: answer exr:f6-13-count-the-rounds
20, 100 và 45. Với 20: 40, 400 và 190.
:::

::: solution exr:f6-13-count-the-rounds
1: hai vòng lặp nối tiếp nhau thì cộng lại, 10 + 10. 2: một vòng lặp trong một vòng lặp thì nhân lên, 10 × 10. 3: vòng lặp trong có 0, 1, 2 và cứ thế tới 9 vòng, và tổng là 10 × 9/2 = 45. Khi $n$ gấp đôi, số thứ nhất gấp đôi, số thứ hai gấp bốn, và số thứ ba gấp 190/45 = 4,2 lần. Với $n$ lớn, số thứ ba tiến gần tới gấp bốn.
:::

::: answer exr:f6-13-doubling-time
Với 20 000 giá trị: khoảng 4 s, 8 s và hơn 0,02 ms một chút. Với một triệu: 200 s, 20 000 s và 0,03 ms.
:::

::: solution exr:f6-13-doubling-time
Một triệu gấp 100 lần 10 000. A tăng như $n$, nên 2 × 100 = 200 s. B tăng như $n^2$, nên 2 × 10 000 = 20 000 s, khoảng năm giờ rưỡi. C cần 14 lần nhìn cho 10 000 giá trị, 15 lần cho 20 000 và 20 lần cho một triệu. Vậy thời gian của nó tăng từ 0,02 lên khoảng 0,02 × 20/14 = 0,03 ms.
:::

::: answer exr:f6-13-which-tool
1 đi dọc, 2 map, 3 danh sách đã xếp, 4 đi dọc.
:::

::: solution exr:f6-13-which-tool
1: phải nhìn mỗi con chim cánh cụt một lần, nên không gì tốt hơn đi dọc. 2: nhiều câu hỏi loại "có trong đó không?" cho cùng một bảng. Đây là việc của map. 3: map không có thứ tự và không thể nói cái gì đứng kế tiếp. Trong một danh sách đã xếp, cái tên kế tiếp nằm ở ô ngay sau. 4: đi dọc một lần tốn ít công hơn mọi sự chuẩn bị.
:::

::: answer exr:f6-13-longest-part
Vòng lặp qua mọi cặp. Chương trình có thể xuống tới 60 s. Nếu chỉ sửa phần hình vẽ thì xuống tới 190 s.
:::

::: solution exr:f6-13-longest-part
Nếu vòng lặp không mất chút thời gian nào, sẽ còn 20 + 30 + 10 = 60 s. Nếu hình vẽ không mất chút thời gian nào, sẽ còn 200 - 10 = 190 s. Vòng lặp ấy còn tăng theo bình phương của dữ liệu, nên sang năm nó sẽ chiếm một phần lớn hơn nữa.
:::

::: answer exr:f6-13-stranger-program
1: nó đếm các loài cây có trong cả hai danh sách. 2: 1,6 tỉ. 3: dùng một map, xem lời giải. 4: dòng cộng 1 vào số đếm. Phiên bản của người lạ cũng sẽ sai.
:::

::: solution exr:f6-13-stranger-program
1. Một cái tên tốt là `countShared(garden, park []string)` (đếm loài chung; garden là vườn, park là công viên), với `shared` thay cho `n`.
2. 40 000 × 40 000 = 1 600 000 000 phép so.
3. Tạo `inGarden := map[string]bool{}` và viết `inGarden[name] = true` cho mỗi tên của khu vườn. Rồi đi dọc danh sách của công viên, và làm `shared++` mỗi khi `inGarden[name]` là đúng. Đó là 40 000 + 40 000 bước. Với một khu vườn có cúc, cỏ ba lá, tầm ma và bồ công anh, và một công viên có cỏ ba lá, mã đề và cúc, cả hai phiên bản đều in 2.
4. Dòng `shared++` sẽ đếm loài ấy hai lần. Vòng lặp trong vòng lặp cũng có điểm yếu ấy: nó tìm thấy loài cây một lần cho mỗi lần `b` ghi tên. Hai phiên bản vẫn giống nhau khi cả hai cùng sai, nên một bài kiểm thử so với phiên bản chậm không tìm ra lỗi này.
:::

::: answer exr:f6-13-missing-words
1: `AC`, `CC`, `TA` và `TT`. 3: `for low <= high`. 4: một bài kiểm thử tìm từng từ của một danh sách ngắn.
:::

::: solution exr:f6-13-missing-words
1. Lần nhìn đầu tiên là vào `GT`, lần thứ hai là vào `CA` hoặc `TG`. Ba từ này được tìm thấy. Với bốn từ kia, chỉ còn một tấm thẻ, khi `low` bằng `high`, và vòng lặp kết thúc trước khi nhìn vào tấm thẻ ấy. Chương trình chỉ in `true` cho `CA`, `GT` và `TG`.
2. Ở đây `high` là tấm thẻ cuối còn trong cuộc chơi, chứ không phải tấm đứng sau nó. Vì thế `low == high` nghĩa là còn một tấm thẻ, chứ không phải không còn tấm nào.
3. Viết `for low <= high`.
4. Hãy thử từng từ của một danh sách bảy từ, và thử cả một danh sách một từ và một danh sách rỗng. Lỗi ở các mép rất hay gặp, như Chương 3 đã kể.
:::

::: answer exr:f6-13-all-places
Các vị trí 8 và 10. Bậc tăng trưởng vẫn như cũ.
:::

::: solution exr:f6-13-all-places
Đừng trả về ở chỗ khớp đầu tiên. Thay vào đó, hãy viết `places = append(places, place)` ở đó, đi tiếp, và trả về `places` sau vòng lặp. Với `GAT` chương trình in `[0 7]`, và với `ATA` nó in `[8 10]`. Hai vị trí này dùng chung chữ A ở vị trí 10. Giờ cách đi dọc luôn đi tới cuối hệ gene, kể cả khi từ nằm ngay ở đầu. Vì thế số bước vẫn tăng cùng nhịp với độ dài.
:::

::: answer exr:f6-13-extra-reads
Một đoạn đọc có mặt $k$ lần cho $k - 1$ lần lặp lại, nhưng cho $k(k-1)/2$ cặp.
:::

::: solution exr:f6-13-extra-reads
Hãy tạo một bản sao, xếp nó bằng `slices.Sort`, và cho `i` đi từ 1 tới cuối. Cộng 1 mỗi khi `order[i] == order[i-1]`. Với `ACG`, `ACG`, `ACG` có 2 lần lặp lại và 3 cặp. Đoạn đọc có 59 bản sao cho 58 lần lặp lại và 1 711 cặp. Vậy vài đoạn đọc có nhiều bản sao làm ra phần lớn số cặp. Con số 324 dễ hiểu hơn: còn lại 676 đoạn đọc khác nhau. Hãy xếp trên một bản sao, vì `slices.Sort` thay đổi chính hàng của bên gọi.
:::

::: answer exr:f6-13-word-length
1: 256 và 65 536. 2: 12 hoặc 16 chữ cái. 3: hơn 16 chữ cái.
:::

::: solution exr:f6-13-word-length
1. $4^4 = 256$, và tất cả đều có trong lambda, không từ nào chỉ có ở một vị trí. $4^8 = 65{,}536$, nhiều hơn 48 495 vị trí trong hệ gene. Vậy mà chỉ có 30 349 từ trong số đó xuất hiện, vì có những từ tình cờ gặp lại vài lần.
2. Với 12 chữ cái, 48 169 trên 48 330 từ có một vị trí, và với 16 chữ cái thì từ nào cũng vậy. Từ ngắn hơn ít khi bị một chữ cái sai trong đoạn đọc làm hỏng. Vì thế 16 tìm được nhiều đoạn đọc hơn 25, và 12 còn tìm được nhiều hơn nữa, nếu sau đó bạn kiểm tra phần còn lại của đoạn đọc.
3. Với 16 chữ cái, số từ có thể có gần bằng số vị trí, nên nhiều từ sẽ tình cờ xuất hiện hai lần. Mỗi chữ cái thêm vào làm số từ tăng gấp bốn. Với 20 chữ cái có $1.1 \times 10^{12}$ từ, khoảng 350 từ cho mỗi vị trí. Khi ấy sự tình cờ chỉ còn là chuyện nhỏ. Những đoạn thật sự lặp lại trong hệ gene thì vẫn còn, và không độ dài từ nào cỡ này xoá được chúng.
:::

::: answer exr:f6-13-shared-map
Không. Đây là một tranh chấp dữ liệu, và một lần chạy không có thông báo nào cũng có thể sai. Hãy cho mỗi goroutine một map riêng, rồi cộng các map ở một chỗ.
:::

::: solution exr:f6-13-shared-map
"Một lần chạy kết thúc mà không có thông báo nào chưa chắc đã đúng, vì các lần đếm có thể mất đi trong im lặng. Cả tám goroutine cùng sửa một map, và những người làm ra Go nói rằng việc đó không an toàn. Hãy để mỗi goroutine điền một map của riêng mình và gửi nó qua một kênh. Một vòng lặp ở cuối nhận tám map và cộng chúng lại. Rồi hãy chạy các bài kiểm thử với `-race`."
:::

::: answer exr:f6-13-four-thirds
$1 + 1/4 + 1/16 + \dots = 4/3$. Có, hai con số khớp nhau.
:::

::: solution exr:f6-13-four-thirds
Chữ cái đầu tiên luôn được so. Chữ thứ hai chỉ được so nếu chữ đầu khớp, với xác suất 1/4. Chữ thứ ba cần hai lần khớp, với xác suất 1/16, và cứ thế. Tổng của chuỗi có hệ số 1/4 là $1/(1 - 1/4) = 4/3$. Từ có 25 chữ cái, nên chuỗi dừng ở đó, nhưng phần còn thiếu quá nhỏ để thấy được. Một triệu chữ cái có 999 976 vị trí, và 4/3 của số ấy là 1 333 301. Chương trình đã đếm 1 333 320, trung bình của 20 từ.
:::

::: answer exr:f6-13-read-a-benchmark
Chênh lệch là 5 %, và mỗi chương trình chạy một lần thì chưa đủ để nói nó có thật.
:::

::: solution exr:f6-13-read-a-benchmark
Hãy lặp lại cả hai benchmark, chẳng hạn mười lần mỗi cái với `-count 10`, xen kẽ nhau và trên một chiếc máy yên tĩnh. Hãy so độ phân tán với chênh lệch, như trong Tập F4. Nếu 5 % vẫn còn, hãy hỏi nó đáng giá bao nhiêu: thêm 60 dòng là thêm 60 chỗ cho một lỗi. Với một chương trình chạy trong một giây, hãy giữ chương trình ngắn.
:::

::: answer exr:f6-13-your-own-clock
Một bảng có một hàng cho mỗi phần, cái lợi lớn nhất mà mỗi phần có thể cho, và một quyết định kèm lí do.
:::

::: hint exr:f6-13-your-own-clock
Hãy dùng `start = time.Now()` trước mỗi phần và in `time.Since(start)` sau nó. Lần chạy đầu tiên trong ngày thường chậm nhất, vì tệp chưa nằm trong bộ nhớ. Khi một phần mất dưới 1 ms, hãy dùng benchmark cho nó. "Không cần làm gì" cũng là một kết quả tốt.
:::

::: answer exr:f6-13-table-and-growth
Thời gian đi dọc và thời gian lập bảng đều tăng cùng nhịp với độ dài, còn thời gian tra từ gần như giữ nguyên.
:::

::: hint exr:f6-13-table-and-growth
Hãy tạo hệ gene với một số mầm cố định, như trong Chương 11, Xúc xắc. Thời gian đi dọc cho một từ là $w$, và thời gian lập bảng là $t$. Nếu một lần tra gần như không tốn gì, thì lập bảng có lợi khi số từ lớn hơn $t/w$. Với lambda, các thời gian của chúng tôi cho biết cỡ của con số ấy: 559 ms cho 1 000 đoạn đọc, và 65 ms cho bảng. Vậy lập bảng có lợi sau khoảng 120 đoạn đọc.
:::
