---
title: Ba mươi lần nhân đôi
source: content/F7-laboratory-methods/09-copying/03-thirty-doublings.md
source_hash: "9d9ca40d"
translator: agent:f7-ch09
reviewed_by: ""
---

Đặt một tấm thẻ lên bàn và lấy một con xúc xắc. Với mỗi tấm thẻ bạn gieo một lần. Nếu ra số chẵn, tấm thẻ có thêm một tấm sinh đôi. Nếu ra số lẻ, nó vẫn một mình và đợi vòng sau. Sau bốn vòng, trung bình hàng thẻ dài bao nhiêu?

Một ống trong máy sao chép cũng như vậy. Không phải phân tử nào cũng được chép trong mỗi vòng. Một mồi có thể không đến kịp, enzyme có thể rơi ra giữa đường, hoặc vòng kết thúc quá sớm. Vậy mỗi phân tử có một *xác suất* được chép, và ta gọi nó là $p$. Với $p = 1$ mọi việc trôi chảy. Với $p = 0$ không có gì xảy ra.

## Quy tắc của các bản sao

Sau $n$ vòng bạn có thể chờ đợi điều gì? Một ống thì tuỳ vào may rủi. Vậy hãy nghĩ đến rất nhiều ống như nhau và lấy trung bình các số của chúng. Trung bình này là *số kì vọng*.

::: proposition prop:f7-09-expected-copies (Số bản sao kì vọng)
Một ống chứa $N$ phân tử. Trong mỗi vòng, mỗi phân tử được chép với cùng xác suất $p$, một số từ 0 đến 1, và phân tử được chép vẫn ở lại trong ống. Xác suất của một phân tử không phụ thuộc vào việc có bao nhiêu phân tử khác. Khi đó số phân tử kì vọng sau $n$ vòng là $N(1+p)^n$.
:::

::: proof
*Một phân tử, một vòng.* Sau vòng ấy nó được tính là 2 với xác suất $p$, và là 1 với xác suất $1-p$. Trung bình là $2p + 1(1-p) = 1 + p$.

*Nhiều phân tử, một vòng.* Giả sử ống chứa $M$ phân tử lúc đầu vòng. Mỗi phân tử trung bình trở thành $1+p$, và các trung bình cộng lại với nhau. Vậy lúc cuối vòng ống trung bình chứa $M(1+p)$.

*Nhiều ống, một vòng.* Các ống có thể có $M$ khác nhau. Mỗi số trung bình được nhân với $1+p$, nên trung bình trên mọi ống cũng được nhân với $1+p$.

*Nhiều vòng.* Lúc đầu mỗi ống chứa $N$. Sau vòng thứ nhất trung bình là $N(1+p)$, sau vòng thứ hai là $N(1+p)(1+p)$, và cứ thế. Sau $n$ vòng, thừa số $1+p$ đứng ở đó $n$ lần.
:::

Thừa số $1+p$ là một số từ 1 đến 2. Nhiều bài báo gọi $p$ là *hiệu suất* và cho nó bằng phần trăm.

::: example ex:f7-09-thirty-rounds (Ba mươi vòng với hai xác suất)
Bắt đầu với một phân tử. Khi mỗi phân tử được chép trong mỗi vòng, $p = 1$, sau 30 vòng có $(1+1)^{30} = 1073741824$ phân tử. Với $p = 0.9$ thì có
$$ (1+0.9)^{30} = 2.30 \times 10^8. $$
Số thứ nhất chia cho số thứ hai là
$$ \frac{1073741824}{2.30 \times 10^8} = 4.7. $$

*Cái nhầm thường gặp* là nói: $p$ kém đi mười phần trăm, vậy trong ống cũng kém đi mười phần trăm. Nhưng mất mát xảy ra trong mỗi vòng và đánh vào mọi vòng theo sau. Một khác biệt nhỏ của $p$ trở thành gần năm lần.
:::

@fig:f7-09-thirty-rounds vẽ cả hai trường hợp.

::: figure fig:f7-09-thirty-rounds {fig=f7-09-thirty-rounds width=1 alt="Hai đồ thị của số phân tử theo vòng từ 0 đến 30, cho p bằng 1 và p bằng 0,9. Phần a có trục thường lên đến một tỉ: cả hai đường nằm bẹt cho đến khoảng vòng 24, rồi đường thứ nhất vọt lên 1,07 tỉ và đường thứ hai lên 0,23. Phần b có trục mà mỗi vạch chia gấp một trăm lần vạch trước: cả hai là những đường thẳng dần dần xa nhau, và kết thúc ở 1,07 tỉ và 230 triệu."}
Cùng những con số ấy hai lần, từ quy tắc $(1+p)^n$. (a) Trên trục thường, dường như suốt 24 vòng không có gì xảy ra. (b) Trên một trục mà mỗi bước là một phép nhân, sự tăng trưởng là một đường thẳng, và bạn thấy vòng 24 chẳng có gì đặc biệt.
:::

Đi ngược lại, quy tắc cho bạn đọc $p$ từ một con số đã công bố.

::: example ex:f7-09-cetus (Những bản sao đầu tiên tốt đến đâu?)
Bài báo năm 1985 cho biết khoảng 220 000 bản sao cho mỗi đoạn ban đầu sau 20 vòng [@saiki1985]. Ta tìm $p$ sao cho $(1+p)^{20} = 220000$. Lấy căn bậc hai mươi của cả hai vế: $220000^{1/20} = 1.85$. Vậy $p$ là khoảng 0,85. Trung bình, trong một vòng có 85 trên 100 phân tử được chép.
:::

## May rủi đến sớm

Quy tắc cho một trung bình. Còn một ống đơn lẻ thì sao?

Hãy bắt đầu với một phân tử và $p = 0.9$. Cứ mười ống thì có một ống mà vòng đầu thất bại, và ống ấy mãi mãi chậm sau một vòng. Khi có một triệu phân tử thì khoảng 900 000 được chép, và lần nào cũng xấp xỉ như vậy. Vậy gần như toàn bộ may rủi nằm ở những vòng đầu, khi ống chỉ có một nhúm phân tử.

Lí thuyết cho biết độ tản của những ống như thế. Với nhiều vòng, độ lệch chuẩn chia cho trung bình là khoảng $\sqrt{(1-p)/((1+p)N)}$. Với $p = 0.9$ và một phân tử, nó là $\sqrt{0.1/1.9} = 0.23$, và với mười phân tử nó là $\sqrt{0.1/19} = 0.073$. Vậy các ống bắt đầu với một phân tử khác nhau cỡ một phần tư trung bình của chúng, còn các ống bắt đầu với mười phân tử khác nhau cỡ 7 phần trăm.

Trước khi sao chép còn một loại may rủi khác: rốt cuộc bao nhiêu phân tử đã lọt vào ống? Nếu một ống trung bình chứa một phân tử thì nhiều ống không có phân tử nào, và vài ống có hai hay ba. @sec:twenty-thousand-tiny-tubes biến may rủi này thành một công cụ.

::: simulation sim:f7-09-cycles (Nhiều ống, nhân bản một cách ngẫu nhiên) {sim=cycles}
Chương trình `cycles` nhân bản mỗi phân tử với xác suất $p = 0.9$ trong mỗi chu kì và lặp lại việc này trong 1 000 ống. Nó ghi kết quả vào `sims/F7/cycles/out/`. Từ một phân tử, sau 30 chu kì các ống có trung bình 231 triệu bản sao, còn $N(1 + p)^n$ cho 230 triệu. Nhưng các ống khác nhau: ống ít nhất có 57 triệu, ống nhiều nhất có 323 triệu. Độ phân tán bằng 21,9 phần trăm của trung bình. Từ mười phân tử, nó là 7,2 phần trăm, và từ 1 000 phân tử, nó là 0,7 phần trăm. Một bản sao bị lỡ trong những chu kì đầu sẽ vắng mặt trong mọi chu kì sau. Chương trình còn theo dõi một dãy pha loãng mười lần cho đến $10^{10}$ phân tử. Một triệu phân tử đạt ngưỡng này ở chu kì 14,35, và mỗi lần pha loãng mười lần tốn thêm 3,59 chu kì. Một phân tử cần 35,91 chu kì, với độ phân tán 0,43.

*Điều nó bỏ qua.* Enzyme thật mất dần hoạt tính và nguyên liệu cạn dần, nên đường cong thật uốn xuống và kết thúc ở một đoạn nằm ngang. Xác suất $p$ thay đổi theo chu kì và theo đoạn DNA. Chương trình không tạo ra bản sao sai. Trong một dãy thật, ống có trung bình một phân tử cũng có thể không có phân tử nào hoặc có hai.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./F7/cycles -p 1`. Lần nào phân tử nào cũng được nhân bản, mọi ống đều như nhau, và một lần pha loãng mười lần tốn 3,32 chu kì. Sau đó hãy chạy với `-p 0.5`. Trước hết hãy nói các đường của dãy pha loãng sẽ gần nhau hơn hay xa nhau hơn.
:::

::: lab lab:f7-09-cards-and-die (Nhân thẻ bằng xúc xắc, từ một thẻ và từ mười thẻ) {kind=home kit=kitchen adult=false hazard=0 minutes=40 days=1 replicates=5 control="một lượt không có xúc xắc, trong đó mỗi thẻ có thêm một thẻ sinh đôi trong mỗi vòng, để biết trước số đếm đúng" people=none organisms=""}
*Câu hỏi.* Bạn bắt đầu năm lần với một thẻ và năm lần với mười thẻ. Cách nào cho các kết quả nằm gần nhau hơn, so với độ lớn của chúng?

*Dự đoán.* Trong mỗi vòng, mỗi thẻ có xác suất một nửa. Hãy viết ra độ dài của hàng thẻ mà bạn chờ đợi sau bốn vòng, từ một thẻ và từ mười thẻ.

::: safety
Thẻ và xúc xắc không có gì nguy hiểm. Khi xong hãy nhặt hết xúc xắc, vì người lớn có thể giẫm phải mà trượt và trẻ nhỏ có thể nuốt.
:::

*Bạn cần* khoảng mười con xúc xắc, một trăm mẩu giấy nhỏ làm thẻ, một cây bút chì và một tờ giấy để ghi số.

1. *Đối chứng trước.* Đặt xuống một thẻ. Trong bốn vòng, mỗi vòng cho mỗi thẻ một thẻ sinh đôi, không gieo xúc xắc. Rồi đếm. Nếu bạn không được 16, cách bạn xếp và đếm có lỗi. Hãy tìm ra lỗi trước khi đi tiếp.
2. Bây giờ đến lượt có may rủi. Đặt xuống một thẻ và gieo một con xúc xắc cho nó. Số chẵn thì nó có thêm một thẻ sinh đôi.
3. Trong mỗi vòng hãy gieo số xúc xắc bằng số thẻ. Đếm các số chẵn và thêm bấy nhiêu thẻ. Làm bốn vòng và ghi lại độ dài của hàng thẻ.
4. Làm như thế năm lần từ một thẻ.
5. Làm năm lần từ mười thẻ. Khi không đủ xúc xắc, hãy gieo chúng hai lượt.

*Xem kết quả.* Tìm trung bình và độ lệch chuẩn của mỗi nhóm năm lần. Rồi chia mỗi độ lệch chuẩn cho trung bình của nó. Tỉ lệ nào nhỏ hơn?

*Điều gì có thể sai?* Một con xúc xắc có thể nghiêng về một phía, và một thẻ có thể bị quên khi đếm. Đối chứng bắt được lỗi thứ hai mà không bắt được lỗi thứ nhất.
:::

Quy tắc nói gì? Từ một thẻ bạn chờ đợi $1.5^4 = 5.06$ thẻ, và từ mười thẻ thì gấp mười lần. Cứ mười sáu hàng thì có một hàng sau bốn vòng vẫn chỉ có một thẻ, vì $0.5^4 = 0.0625$.

## Khi sự nhân đôi dừng lại

$N(1+p)^n$ lớn lên mãi mãi, còn một cái ống thì không. Sau một lúc, các viên gạch dựng mạch và các mồi ít đi, enzyme có nhiều khuôn hơn mức nó phục vụ nổi, và các mạch đã xong tìm thấy nhau trước khi một mồi kịp ngồi xuống. Vì vậy $p$ nhỏ dần từ vòng này sang vòng khác, và đường cong uốn lại rồi nằm bẹt. Phần bẹt này gọi là *đoạn bình nguyên*.

Mệnh đề giả định một $p$ duy nhất cho mọi vòng. Nó nói về đoạn dốc, không nói về đoạn bình nguyên. Hãy nhớ điều này, vì mục sau cần đến nó.

::: check chk:f7-09-two-tubes
Ống A bắt đầu với 100 phân tử và $p = 0.8$. Ống B bắt đầu với 10 phân tử và $p = 1$. (a) Ống nào chứa nhiều hơn sau 20 vòng? (b) Sau bao nhiêu vòng thì chúng bằng nhau? Hãy thử 21, 22 và 23. (c) Điều này có nghĩa gì khi so sánh hai đoạn DNA khác nhau?
:::
