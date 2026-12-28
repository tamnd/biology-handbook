---
title: Một bản sao thắng hết
source: content/E1-evolution/07-chance/04-one-copy-takes-all.md
source_hash: fab4b983
translator: agent:e1-ch07
reviewed_by: ""
---

Một ngôi làng nhỏ có 20 gia đình, mỗi gia đình một họ khác nhau. Con lấy họ của cha. Có người cha chỉ có con gái, có người không có con, và có người có bốn con trai. Không ai chọn một họ vì nó hay hơn. Hãy trở lại sau một trăm thế hệ không có người mới đến, và chỉ còn vài họ. Đợi lâu hơn nữa, và còn một họ.

Các bản sao của một gene trong quần thể cũng làm như thế. Một thế hệ có $N$ bản sao, và vài bản không để lại bản nào ở thế hệ sau. Dòng của những bản khác đi tiếp, và một số dòng ấy kết thúc về sau. Số dòng chỉ có thể giảm, vì không dòng cũ nào bắt đầu lại. Cuối cùng mọi bản sao đều đến từ một bản.

@fig:e1-07-lines-of-descent vẽ điều đó cho sáu bản sao. Hãy đọc hình từ dưới cùng, tức là hôm nay, rồi đi lên. Hai bản sao của hôm nay có thể có cùng bản gốc. Khi đó dòng của chúng nhập lại. Đi lên đủ xa thì cả sáu dòng đã nhập vào một bản sao của thời xa xưa.

::: figure fig:e1-07-lines-of-descent {fig=e1-07-lines-of-descent width=0.9 alt="Một lưới chấm có chín hàng, mỗi hàng sáu chấm. Hàng trên cùng ghi xa xưa và hàng dưới cùng ghi hôm nay. Các nét mảnh nối mỗi chấm với chấm gốc của nó ở hàng trên. Các nét đậm đánh dấu tổ tiên của sáu chấm hôm nay. Đi lên trên, các nét đậm nhập lại, từ sáu còn bốn, còn ba, còn hai, và cuối cùng còn một chấm ở gần đỉnh. Mọi dòng khác kết thúc trên đường đi xuống."}
Các dòng con cháu của sáu bản sao gene qua chín thế hệ, một ví dụ với những lần bốc được đặt ra. Mỗi chấm là một bản sao, và một nét nối nó với bản mà nó được sao ra. Hãy theo các nét đậm từ hôm nay đi lên: chúng nhập lại cho đến khi còn một bản sao. Năm bản sao cùng thời với nó không có bản nào hôm nay.
:::

Điều này có nghĩa gì với một biến thể? Nếu tổ tiên duy nhất ấy mang biến thể đỏ, thì mọi bản sao hôm nay đều đỏ, trừ khi có một [[mutation>|đột biến]] mới xuất hiện dọc đường. Nếu nó mang biến thể trắng, tất cả đều trắng.

::: definition def:e1-07-fixation (Sự cố định) {lean="none: a term of biology, not a statement of mathematics"}
Một biến thể đạt tới **sự cố định** trong một quần thể khi mọi bản sao của gene trong quần thể đều thuộc biến thể ấy. Ta nói biến thể đã được *cố định*, và tỉ lệ của nó là 1.
:::

Chữ này nghe chắc chắn, nhưng nó chỉ đúng cho một quần thể ở một thời điểm. Ngày mai một đột biến có thể tạo ra một biến thể mới, hoặc một vị khách có thể mang biến thể cũ trở lại.

## Đó sẽ là bản sao nào?

Đây là câu hỏi chính. Trong $N$ bản sao của hôm nay, bản nào sẽ là tổ tiên của tất cả? Nếu không biến thể nào tốt hơn, không có gì làm một bản sao nổi bật. Mỗi bản sao có cùng xác suất, 1 trên $N$. Bây giờ 4 trong 20 bản sao là đỏ. Xác suất để kẻ thắng là một bản đỏ là 4 trên 20, tức là 0,2. Đó chính là tỉ lệ đỏ hôm nay.

::: proposition prop:e1-07-fixation-is-share (Xác suất cố định bằng tỉ lệ) {lean="none: one step from the two propositions before it, written out in the proof"}
Dưới các giả thiết của @prop:e1-07-mean-share-stays, một biến thể trung tính hiện có tỉ lệ $p$ sẽ được cố định ở một lúc nào đó về sau với xác suất $p$. Nó sẽ mất đi với xác suất $1 - p$.
:::

::: proof
Theo @eq:e1-07-variety-falls, độ đa dạng kì vọng tiến về 0 khi các thế hệ trôi qua. Vậy sau một thời gian đủ dài, mỗi quần thể chỉ còn một biến thể, với xác suất gần 1 đến mức nào tuỳ ý. Trong một quần thể như vậy, tỉ lệ của biến thể đang xét là 1 nếu nó được cố định và 0 nếu nó mất. Gọi $f$ là xác suất để nó được cố định. Tỉ lệ kì vọng ở cuối là $f \times 1 + (1 - f) \times 0 = f$. Theo @prop:e1-07-mean-share-stays, tỉ lệ kì vọng chưa hề thay đổi, nên nó vẫn là $p$. Do đó $f = p$.
:::

Chứng minh này dùng cả hai quy tắc của chương. Quy tắc thứ nhất nói trung bình ở đâu. Quy tắc thứ hai nói rằng cuối cùng không còn gì ở giữa 0 và 1. Hai quy tắc cùng nhau chỉ để lại một đáp án.

::: example ex:e1-07-new-mutation (Một bản sao mới)
Một đột biến tạo ra một bản sao trung tính mới trong một quần thể có $N = 20$ bản sao. Tỉ lệ của nó là $1/20 = 0.05$. Nó sẽ chiếm trọn quần thể với xác suất 0,05, và sẽ mất với xác suất 0,95.

Thường thì kết cục đến ngay. Bản sao mới vắng mặt ở thế hệ sau nếu không lần bốc nào trong 20 lần trúng nó. Một lần bốc trượt nó với xác suất $19/20 = 0.95$, và cả 20 lần đều trượt với xác suất $0.95^{20} = 0.36$. Vậy hơn một phần ba số biến thể trung tính mới biến mất sau một thế hệ.

Trong một quần thể có $N = 1{,}000$ bản sao, xác suất chiếm trọn chỉ là 0,001. Xác suất mất ngay ở thế hệ đầu là $0.999^{1000} = 0.37$, gần như trước.
:::

Đó là câu trả lời cho câu hỏi thứ hai trong phần tiên đoán. Xác suất là 4 trên 20, tức là 0,2. Mô phỏng cho 0,2068 trong 10 000 lần chạy, gần 0,2 đúng mức mà số lần chạy này cho phép chờ đợi.

## Chậm, lặng lẽ và ở khắp nơi

Việc này mất bao lâu? Với những biến thể thật sự được cố định, thời gian vào cỡ hai lần $N$ thế hệ. Một cốc 20 hạt cần vài chục thế hệ. Một quần thể một triệu bản sao cần hàng triệu thế hệ, lâu hơn nhiều so với thời gian mà phần lớn các quần thể giữ nguyên kích thước. Vậy sự cố định do ngẫu nhiên trong một quần thể lớn thì chậm. Nó không vì thế mà hiếm, vì trong một quần thể lớn có nhiều đột biến trung tính mới bắt đầu cùng lúc. Tập E6 ghép hai điều này lại và tìm thấy trong đó một chiếc đồng hồ.

Hãy để ý rằng biến thể ấy không giúp ai cả. Thế mà ở một số vị trí trong DNA, mọi cá thể đang sống của một loài đều mang cùng một chữ cái, và ở nhiều vị trí như vậy, ngẫu nhiên là một cách giải thích đủ tốt. Khi bạn thấy mọi cá thể của một loài có chung một đặc điểm, bạn chưa chứng tỏ được rằng đặc điểm ấy có ích.

::: check chk:e1-07-lost-or-fixed
Một biến thể trung tính có tỉ lệ 0,7 trong một quần thể ốc hiếm. Hãy cho biết xác suất để cuối cùng nó được cố định và xác suất để nó mất. Câu trả lời có đổi không nếu quần thể có 50 bản sao hay 5 000 bản sao? Cái gì thì thay đổi?
:::

::: check chk:e1-07-read-lines
Trong @fig:e1-07-lines-of-descent, hãy tìm hàng mà ở đó chỉ hai trong sáu bản sao là tổ tiên của các bản sao hôm nay. Điều gì đã xảy ra với dòng của bốn bản còn lại?
:::

::: check chk:e1-07-shared-feature
Mọi cá thể của một loài bọ cánh cứng có cùng một chữ cái ở một vị trí trong DNA. Một học sinh nói: "Vậy chữ cái này phải có ích." Hãy nêu một cách giải thích khác, và nói bạn sẽ xem xét điều gì tiếp theo.
:::
