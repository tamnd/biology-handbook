---
title: Một trình tự chính xác
source: content/M1-proteins-and-enzymes/03-reading-a-sequence/05-one-exact-sequence.md
source_hash: "771ad359"
translator: agent:m1-ch03
reviewed_by: ""
---

Người thợ uốn những lọn tóc bền lâu bẻ gãy các cầu sulfur trong tóc, uốn tóc, rồi đóng các cầu lại. Tóc có đầy những cầu ấy. Insulin có ba, mà nó là một phân tử nhỏ. Hai mạch bên cysteine có thể bỏ hydrogen của mình và nối với nhau, sulfur với sulfur. Đó là một [[disulfide-bond>|liên kết disulfide]], và Chương 6, Trình tự nắm giữ nếp gấp, bàn về việc nó làm gì cho một protein. Với Sanger, đây là bài toán cuối cùng, và là bài toán trơn tuột nhất.

## Sulfur nào giữ sulfur nào?

Đến năm 1953 người ta đã biết thứ tự của cả hai chuỗi: 30 gốc ở B, và 21 gốc ở A [@sangerthompson1953]. Cysteine đứng ở bốn chỗ trong A và ở hai chỗ trong B. Vậy có sáu nguyên tử sulfur và ba cầu. Nhưng cysteine nào nối với cysteine nào?

Cách tìm có vẻ dễ thấy. Hãy cắt *cả* phân tử insulin, với các cầu còn đóng. Tìm những mảnh gồm hai chuỗi ngắn và một cầu. Rồi bẻ cầu trong mảnh ấy và đọc hai nửa.

Lúc đầu việc này hỏng. Có quá nhiều mảnh khác nhau mang một cầu, nhiều hơn số mà một cấu trúc có thể cho. Các cầu đã di chuyển. Trong dung dịch trung tính hay base, và theo một cách khác trong acid mạnh, một liên kết disulfide có thể đổi bạn với liên kết bên cạnh [@ryle1955]. Lối ra là tìm những điều kiện mà sự đổi chỗ này chậm, hoặc tìm một chất kìm nó lại, và thử từng cách với một hỗn hợp đã biết.

::: pitfall pit:m1-03-the-method-makes-it (Phương pháp có thể tạo ra thứ bạn tìm thấy)
Một mảnh nằm trong cốc lúc cuối chưa chắc đã có trong protein lúc đầu. Các cầu đổi bạn, một enzyme có thể nối hai đầu, còn acid nóng phá huỷ tryptophan và biến asparagine thành aspartic acid. Vậy câu hỏi cho mỗi phương pháp là: nó làm gì với một chất mà tôi đã biết?
:::

Câu trả lời đến năm 1955 [@ryle1955]. @fig:m1-03-insulin-chains cho thấy nó. Hai cầu nối hai chuỗi: A7 với B7, và A20 với B19. Cầu thứ ba, từ A6 đến A11, tạo một cái vòng bên trong chuỗi A. Đó là protein đầu tiên mà người ta biết hết mọi mắt xích và mọi cầu.

::: figure fig:m1-03-insulin-chains {fig=m1-03-insulin-chains width=1 alt="Hai chuỗi của insulin bò là hai hàng hạt, mỗi hạt một chữ. Chuỗi A ở trên có 21 hạt, GIVEQCCASVCSLYQLENYCN. Chuỗi B ở dưới có 30 hạt, FVNQHLCGSHLVEALYLVCGERGFFYTPKA. Các đường nối A7 với B7 và A20 với B19, và một vòm phía trên chuỗi A nối A6 với A11. Các gốc dầu, các gốc phân cực, các gốc dương có dấu cộng và các gốc âm có dấu trừ được tô khác nhau. Một khung đánh dấu các gốc A8 đến A10 và B30, nơi insulin của lợn, cừu, bò và người khác nhau."}
Insulin bò: mọi gốc và cả ba cầu. Các khung đánh dấu bốn vị trí mà insulin của bốn loài khác nhau. Hình vẽ cho thấy thứ tự chứ không cho thấy hình dạng trong không gian.
:::

## Trong đó có một mẫu lặp không?

Trong những năm 1930 Max Bergmann và Carl Niemann đã đề xuất rằng một protein lặp lại các gốc ở những khoảng cách đều nhau, một loại ở mỗi vị trí thứ hai, một loại khác ở mỗi vị trí thứ tư, và cứ thế [@bergmannniemann1938]. Nếu vậy, thuỷ phân hoàn toàn là đủ để biết một protein. Albert Charles Chibnall, người đứng đầu khoa nơi Sanger làm việc, gọi điều này là "sức thôi miên của thuật số học" [@garciasancho2010].

::: example ex:m1-03-look-for-a-beat (Tìm một nhịp trong chuỗi B)
Quy tắc khoảng cách đều đưa ra một tiên đoán, vậy hãy thử nó. Chuỗi B là

FVNQHLCGSH LVEALYLVCG ERGFFYTPKA

*Leucine* (L) đứng ở 6, 11, 15 và 17. Các khoảng cách là 5, 4 và 2. *Phenylalanine* (F) đứng ở 1, 24 và 25, với các khoảng cách 23 và 1. *Glycine* (G) đứng ở 8, 20 và 23, với các khoảng cách 12 và 3.

Một mẫu đều đặn sẽ cho những khoảng cách bằng nhau với mỗi loại. Cả ba loại đều không có. Chuỗi B không giữ nhịp nào.
:::

Năm 1951 Sanger và Tuppy viết rằng kết quả của họ không cho thấy một cách sắp xếp đều đặn đơn giản nào [@sangertuppy1951b]. (Có những protein giữ nhịp. Collagen trong da bạn có glycine ở mỗi vị trí thứ ba. Chương 7, Những sợi bền, cho thấy điều đó đem lại gì. Nhưng đó không phải là luật cho mọi protein.)

## Trình tự là gì

::: definition def:m1-03-primary-structure (Cấu trúc bậc một) {lean="none: a term of biochemistry"}
**Cấu trúc bậc một** của một protein là thứ tự các gốc amino acid trong mỗi chuỗi của nó, từ đầu amino đến đầu carboxyl, cùng với vị trí của các liên kết disulfide. Riêng thứ tự ấy gọi là *trình tự*.
:::

::: principle prin:m1-03-exact-sequence (Một protein có một trình tự chính xác) {scope="những protein mà tế bào làm ra trên ribosome" evidence=ev:m1-03-one-order}
Mọi phân tử của một loại protein từ một nguồn có cùng một trình tự, và trình tự ấy không theo một quy tắc lặp đơn giản nào.

*Ngoại lệ.* Một người có thể mang hai dạng của một gene và làm ra hai phiên bản của một protein. Ribosome thỉnh thoảng đặt nhầm một gốc. Và tế bào cắt các chuỗi và sửa các mạch bên sau khi làm ra chúng, nên một số phân tử của cùng một loại khác các phân tử kia.
:::

Một trình tự đặc biệt đến mức nào? Có 20 loại gốc, nên một chuỗi hai gốc có $20 \times 20 = 400$ thứ tự có thể. Với 51 vị trí, con số là $20^{51}$, một số có 67 chữ số. Không định luật hoá học nào chọn insulin ra khỏi đám ấy. Vậy phải có thứ gì đó cho tế bào biết cần làm trình tự nào. Câu trả lời nằm trong gene, và Tập G2 kể một gene viết ra một trình tự bằng cách nào.

Hai chuỗi tìm thấy nhau trong tế bào ra sao? Chúng không cần tìm. Tế bào làm ra một chuỗi dài duy nhất, đóng các cầu, rồi cắt bỏ một mảnh ở giữa [@steiner1967]. Hai chuỗi của insulin là phần còn lại.

## Cùng một việc, một trình tự khác

Phòng thí nghiệm của Sanger đi tiếp sang insulin của lợn và của cừu [@brown1955]. Cả ba con vật đều có 21 và 30 gốc, và cùng những cầu ấy. Những khác biệt duy nhất giữa chúng nằm ở chuỗi A, tại ba vị trí cạnh nhau.

| Insulin của | A8 | A9 | A10 | B30 |
| --- | --- | --- | --- | --- |
| bò | Ala | Ser | Val | Ala |
| cừu | Ala | Gly | Val | Ala |
| lợn | Thr | Ser | Ile | Ala |
| người | Thr | Ser | Ile | Thr |

Bảng lấy từ các mục của bốn loài trong UniProt [@uniprotinsulincattle; @uniprotinsulinsheep; @uniprotinsulinpig; @uniprotinsulinhuman]. 47 vị trí còn lại giống nhau ở cả bốn. Vậy ở bốn vị trí này, một thay đổi ít gây hại cho công việc của insulin. Còn 47 vị trí kia? Hoặc một thay đổi ở đó sẽ gây hại, và những con vật mang nó để lại ít con hơn, hoặc ở đó chưa từng có thay đổi. Bốn loài không đủ để phân biệt hai khả năng. Chương 16, Các họ protein, so sánh nhiều trình tự và đi xa hơn.

::: check chk:m1-03-count-differences
Insulin của cừu khác insulin của lợn ở bao nhiêu vị trí? Và khác insulin của người ở bao nhiêu?
:::
