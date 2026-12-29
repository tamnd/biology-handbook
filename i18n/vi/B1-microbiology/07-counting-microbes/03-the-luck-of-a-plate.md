---
title: Vận may của một cái đĩa
source: content/B1-microbiology/07-counting-microbes/03-the-luck-of-a-plate.md
source_hash: "c181c110"
translator: agent:b1-ch07
reviewed_by: ""
---

William Sealy Gosset là nhà nấu bia ở hãng Guinness tại Dublin. Một nhà máy bia phải biết bao nhiêu nấm men đi vào bia, nên phải có người nhìn qua kính hiển vi và đếm. Gosset muốn biết một số đếm như thế đáng tin đến đâu. Ông công bố câu trả lời năm 1907, và kí tên là "Student" [@student1907].

Câu hỏi của Student hợp với mọi cái đĩa và mọi tấm lưới của chương này. Nếu không ai mắc lỗi, hai số đếm của cùng một chất lỏng đã trộn kĩ khác nhau bao nhiêu?

## 400 ô vuông nấm men

::: evidence ev:b1-07-students-squares (Những ô vuông bằng nhau thì không đều nhau đến đâu?)
*Câu hỏi.* Nếu các tế bào nằm rải một cách ngẫu nhiên, vài ô của lưới nhận nhiều hơn và vài ô nhận ít hơn. Bao nhiêu? Lí thuyết nói rằng ngẫu nhiên đi theo khuôn mẫu của Poisson.

*Phương pháp.* Student đếm tế bào nấm men trong 400 ô vuông nhỏ, gộp lại phủ một milimét vuông. Ông làm việc này với bốn chất lỏng, từ loãng đến đặc [@student1907].

*Đối chứng.* Ở đây người ta so sánh với một phép tính. Lí thuyết cần một con số từ phép đếm, là trung bình, rồi nói trước có bao nhiêu ô chứa 0, 1, 2 tế bào và cứ thế. Nếu các tế bào đẩy nhau ra, các ô sẽ đều nhau quá mức. Nếu chúng dính vào nhau, sẽ có quá nhiều ô trống và quá nhiều ô chật.

*Kết quả.* Trong chất lỏng đặc nhất, các ô chứa từ 1 đến 12 tế bào, trung bình 4,68. Độ lệch chuẩn là 2,11, và lí thuyết cho $\sqrt{4.68} = 2.16$. Số ô ứng với mỗi số đếm nằm gần số tính được, như @fig:b1-07-luck cho thấy.

*Loại trừ.* Rằng một số đếm không đều phải do người đếm cẩu thả hay chất lỏng trộn dở. Một mình ngẫu nhiên đã tạo ra một ô có 1 và một ô khác có 12.

*Còn bỏ ngỏ.* Khuôn mẫu này đúng khi các tế bào rơi xuống từng cái một. Student cảnh báo rằng sai số lớn lên khi các tế bào dính nhau thành cụm.
:::

::: figure fig:b1-07-luck {fig=b1-07-luck width=1 alt="Hai phần. Phần a, một biểu đồ cột: trục ngang là số tế bào nấm men trong một ô vuông, từ 0 đến 12, và trục đứng là số ô vuông, từ 0 đến 90. Các cột cao 0, 20, 43, 53, 86, 70, 54, 37, 18, 10, 5, 2 và 2. Các chấm của số tính được nằm gần đỉnh cột. Phần b, một đồ thị: trục ngang là số khuẩn lạc trên một đĩa, từ 10 đến 1 000, và trục đứng là sai số theo phần trăm, từ 0 đến 35. Một đường cong, ngẫu nhiên, giảm từ 32 ở mốc 10 xuống 3 ở mốc 1 000. Đường cong kia, khuẩn lạc che khuất nhau, tăng từ gần 0 đến 26. Khoảng từ 30 đến 300 được tô nền."}
May rủi trong một số đếm. (a) Tế bào nấm men trong 400 ô vuông: các cột là số đếm của Student, các chấm là khuôn mẫu Poisson tính cho trung bình 4,68. Vẽ từ bảng trong [@student1907]. (b) Hai sai số của một đĩa. Ngẫu nhiên là độ lệch chuẩn theo phần trăm của số đếm. Đường cong thứ hai đến từ một mô hình với kích thước đặt ra: hai khuẩn lạc có tâm gần nhau hơn \qty{1}{mm} trông như một, trên một đĩa rộng \qty{82}{mm}.
:::

## Căn bậc hai từ đâu ra

Trong Tập F1 bạn đã gặp hai sự thật về một số đếm nhỏ do ngẫu nhiên cai quản. Độ tản xấp xỉ căn bậc hai của trung bình, và phần các trường hợp trống là $e$ luỹ thừa trừ trung bình. Bây giờ bạn có thể thấy vì sao điều thứ nhất đúng. Bạn cần một ý từ G1, [[binomial-distribution|phân phối nhị thức]], và một ý từ F4, rằng phương sai của những thứ độc lập thì cộng lại.

::: proposition prop:b1-07-count-spread (Độ tản của một số đếm) {lean="none: a sum of the variances of independent cells, proved in the text; a tie to Lean can come later"}
Một chất lỏng chứa $n$ tế bào. Mỗi tế bào rơi vào phần được đếm với cùng một xác suất $p$, dù các tế bào khác làm gì. Khi đó số đếm có trung bình $np$ và phương sai $np(1-p)$. Khi phần được đếm là một phần nhỏ của chất lỏng, phương sai gần bằng trung bình, và độ lệch chuẩn gần bằng $\sqrt{np}$.
:::

::: proof
Hãy theo dõi một tế bào. Nó cộng thêm 1 vào số đếm với xác suất $p$, và 0 trong trường hợp còn lại. Trung bình nó cộng thêm $p$. Bình phương của phần nó cộng thêm cũng là 1 hoặc 0, với cùng các xác suất ấy, nên trung bình của bình phương cũng là $p$. Phương sai của nó là trung bình của bình phương trừ bình phương của trung bình, $p - p^2 = p(1-p)$.

Số đếm là tổng trên $n$ tế bào như thế. Các trung bình cộng lại thành $np$. Vì các tế bào không ảnh hưởng đến nhau, các phương sai cũng cộng lại, thành $np(1-p)$. Nếu $p$ nhỏ thì $1-p$ gần bằng 1. Với một đĩa nhận một phần trăm mililit từ một cái cốc, $p$ nhỏ đến mức không số đếm nào cho thấy được sự khác biệt.
:::

Điều kiện ở đây làm phần việc chính: dù các tế bào khác làm gì. Trong một cụm, các tế bào rơi xuống cùng nhau, khi đó phép chứng minh hỏng và độ tản lớn lên.

::: example ex:b1-07-hundred-and-ten (Một số đếm 100)
*Nó chắc đến đâu?* Một đĩa có 100 khuẩn lạc. Độ lệch chuẩn khoảng $\sqrt{100} = 10$, một phần mười của số đếm. Khoảng 95 trong 100 số đếm như thế nằm trong vòng hai độ lệch chuẩn quanh trung bình. Vậy trung bình có lẽ nằm giữa 80 và 120.

*Một ống loãng hơn.* Đĩa của ống tiếp theo có 10. Bây giờ độ lệch chuẩn là $\sqrt{10} = 3.2$, khoảng một phần ba của số đếm.

*Nhiều đĩa hơn.* Ba đĩa của ống thứ nhất có 100, 92 và 111 khuẩn lạc. Gộp lại đó là một số đếm 303, với độ lệch chuẩn $\sqrt{303} = 17.4$, tức 5,7 phần trăm. Muốn sai số nhỏ đi một nửa, bạn cần số khuẩn lạc gấp bốn.
:::

100 khuẩn lạc nằm trên một đĩa hay trên mười đĩa thì cũng như nhau. Student nói thế này: độ chính xác phụ thuộc vào số tế bào bạn đếm, chứ không phụ thuộc vào việc chất lỏng loãng đến đâu.

Câu hỏi thứ nhất trong phần dự đoán của bạn bây giờ có câu trả lời. Sau đĩa đầu có 100, ba đĩa kia rất có thể có 88, 104 và 115. Ba đĩa cùng có 100, 100 và 100 sẽ là lí do để hỏi xem ai đã đếm.

## Vì sao từ 30 đến 300?

Nhiều sách nói: hãy đếm những đĩa có từ 30 đến 300 khuẩn lạc. Phần (b) của @fig:b1-07-luck cho thấy một quy tắc như thế từ đâu ra.

*Phía dưới.* Với 30 khuẩn lạc, độ lệch chuẩn là $\sqrt{30} = 5.5$, tức 18 phần trăm. Với 10 khuẩn lạc, nó là 32 phần trăm. Một đĩa thưa là một đĩa trung thực, nhưng tiếng nói của may rủi trong đó rất to.

*Phía trên.* Trên một đĩa đầy, các khuẩn lạc chạm vào nhau, và hai khuẩn lạc chạm nhau bị đếm thành một. Chúng còn chia nhau thức ăn, nên những khuẩn lạc đến muộn vẫn nhỏ hoặc không xuất hiện. Trong mô hình của ta, một đĩa có 300 khuẩn lạc mất 8 trong mỗi 100, và sai số chỉ đi về một phía, luôn luôn quá thấp. Thêm đĩa cũng không chữa được.

Giữa hai phía ấy có một cửa sổ, và các mép của nó là một lựa chọn chứ không phải một định luật của tự nhiên. Robert Breed và W. D. Dotterrer xem xét 1 435 đĩa từ việc kiểm tra sữa vào năm 1916. Những đĩa có hơn 40 và chưa đến 200 khuẩn lạc khớp với nhau nhất [@breed1916; @otoole2016]. Diane Tomasiewicz và cộng sự làm lại phép thử với 65 mẫu sữa tươi chưa xử lí và đề nghị từ 25 đến 250 [@tomasiewicz1980]. Nếu bạn gặp một cửa sổ khác trong một cuốn sách khác, hãy hỏi các khuẩn lạc lớn đến đâu.

## Không có gì nghĩa là gì?

Một đĩa không có khuẩn lạc không nói "không có tế bào nào". Nó nói "không có tế bào nào trong phần mà tôi đã nhìn". Sự thật thứ hai của F1 cho biết điều ấy đáng giá bao nhiêu. Nếu trung bình là 3, xác suất có một đĩa trống là $e^{-3} = 0.05$, một phần hai mươi. Vậy một đĩa trống làm cho một trung bình trên 3 khó xảy ra, và không nói gì thêm.

::: example ex:b1-07-nothing-in-100 (Không có gì trong 100 mililit)
Tổ chức Y tế Thế giới yêu cầu rằng không được phát hiện *E. coli* trong bất kì mẫu \qty{100}{mL} nước uống nào [@who2017water]. Vi khuẩn này sống trong ruột. Nơi nào nó xuất hiện thì đã có thứ gì đó từ ruột đi vào nước.

*Giả sử* một thứ nước có trung bình 3 tế bào như thế trong mỗi 100 mililit. Khi đó cứ hai mươi mẫu thì một mẫu không có tế bào nào, do may rủi.

*Giả sử* nó có 1 tế bào cho mỗi 100 mililit. Khi đó $e^{-1} = 0.37$, tức hơn một phần ba số mẫu, sẽ không có tế bào nào.

*Vậy* một mẫu sạch là một tin yếu. Vì thế các nhà máy nước lấy mẫu hết lần này đến lần khác, và xem xét toàn bộ đường đi của nước từ nguồn đến vòi.
:::

::: simulation sim:b1-07-plates (Mười nghìn đĩa từ một mẻ cấy) {sim=plates}
Chương trình `plates` bắt đầu với 100 triệu tế bào *E. coli* K-12 sống trong một mililít. Nó pha loãng qua năm ống, mỗi ống loãng gấp mười ống trước, rồi cho một phần mười mililít lên một đĩa. Mỗi tế bào đi theo pipette một cách ngẫu nhiên, bất kể các tế bào khác ra sao. Nó làm như vậy 10 000 lần, mỗi lần với một dãy pha loãng mới. Các số đếm có trung bình 99,95 và phương sai 100,8, nên phương sai bằng trung bình, sai khác chỉ do may rủi. Độ lệch chuẩn là 10,04. Năm đĩa đầu tiên có 99, 106, 123, 113 và 102 khuẩn lạc, và không ai làm sai điều gì. Cứ 100 đĩa thì 96,1 đĩa có từ 80 đến 120 khuẩn lạc. Ở ống ngay trước, trung bình là 1 000 và độ lệch chuẩn là 31. Ở ống ngay sau, hai số ấy là 10 và 3,2. Kết quả nằm trong `sims/B1/plates/out/`.

*Điều nó bỏ qua.* Hai khuẩn lạc chạm nhau vẫn được đếm là hai. Không có tế bào nào dính thành chuỗi, và mỗi tế bào sống tạo thành một khuẩn lạc. Các thể tích đều chính xác.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./B1/plates -pipette 5`. Bây giờ mỗi thể tích có sai số 5 phần trăm. Trung bình vẫn là 100, nhưng độ lệch chuẩn tăng lên 15,8. Sau đó hãy đổi số mầm bằng `-seed` và xem lại năm đĩa đầu tiên. Bạn sẽ nói gì về một người lúc nào cũng báo cáo 100?
:::

::: lab lab:b1-07-count-the-colonies (Đếm khuẩn lạc) {kind=data data=drawn-plates minutes=60}
*Câu hỏi.* Một chương trình đã trải một cốc nước đặt ra lên năm đĩa. Nó biết có bao nhiêu tế bào trong một mililit. Từ các đĩa, bạn đến gần con số ấy được bao nhiêu?

*Dự đoán của bạn.* Nhìn @fig:b1-07-lab-plates trong mười giây. Hãy viết ra đĩa mà bạn tin nhất, và một ước đoán đầu tiên cho số tế bào trong một mililit.

*Cách làm.* Bạn cần hình vẽ, một cây bút chì và một máy tính cầm tay. Cho bước 4 và 5 bạn cần bảng `data/B1/drawn-plates/extract/colonies.csv` và một chương trình bảng tính. Trong bài này không có gì sống, nên nó không cần quy tắc an toàn. Đừng mở `fetch.py` trước khi xong, vì sự thật nằm trong đó.

1. Mỗi đĩa nhận \qty{0.1}{mL} của ống được ghi dưới nó. Hãy đếm khuẩn lạc trên B1, B2 và B3. Chấm một chấm lên mỗi khuẩn lạc bạn đã đếm.
2. Tính số CFU trong một mililit từ mỗi đĩa trong ba đĩa. Rồi cộng ba số đếm và tính ra một con số tốt hơn. Cho biết độ lệch chuẩn của nó.
3. Đếm đĩa C, tính con số của nó và độ lệch chuẩn. Nó có khớp không?
4. Đếm đĩa A thật kĩ. Rồi đếm số hàng của nó trong bảng, nơi các khuẩn lạc không thể che nhau. Bạn đã bỏ sót bao nhiêu?
5. Bạn sẽ in con số nào trong các con số của mình, và với bao nhiêu chữ số?

*Bạn sẽ thấy gì.*

| Đĩa | Đếm được | Độ lệch chuẩn của số đếm | Con số của bạn cho một mililit |
| --- | --- | --- | --- |
| B1, B2, B3 gộp lại | gần 100 | gần 10 | giữa 300 000 và 400 000 |
| C | vài khuẩn lạc | bằng nửa số đếm, hoặc hơn | bất cứ đâu |
| A bằng mắt | ít hơn nhiều so với bảng | nhỏ | quá thấp |

*Điều gì có thể sai.* Bạn có thể đếm hai khuẩn lạc chạm nhau thành một, trên các đĩa B cũng vậy. Chương trình đặt các tế bào từng cái một và đều khắp đĩa. Tế bào thật đến theo chuỗi, và một đĩa thật thường dày hơn ở mép.

*Tiếp theo.* Bạn được trải thêm mười đĩa của một ống. Bạn lấy ống nào, và độ lệch chuẩn của bạn sẽ là bao nhiêu?
:::

::: figure fig:b1-07-lab-plates {fig=b1-07-lab-plates width=1 alt="Năm đĩa tròn có các khuẩn lạc vẽ. Đĩa A, từ ống một phần trăm, chật kín vài trăm đốm, và nhiều đốm chạm nhau. Các đĩa B1, B2 và B3, từ ống một phần nghìn, mỗi đĩa có vài chục đốm rời nhau. Đĩa C, từ ống một phần mười nghìn, có hai đốm."}
Năm đĩa của một cái cốc đặt ra, do một chương trình vẽ. Mỗi đĩa nhận \qty{0.1}{mL}. Dữ liệu ở trong `data/B1/drawn-plates/`.
:::

::: check chk:b1-07-lab-truth
Hãy làm câu này sau bài thực hành, vì câu trả lời nói ra sự thật đằng sau các đĩa. Con số của bạn từ B1 đến B3 cách sự thật bao nhiêu độ lệch chuẩn?
:::

Đếm bằng đĩa mất nhiều ngày, đếm trên lưới mất một giờ. Một mẻ cấy đang mọc thì không đợi. Với nó có một cách chỉ mất một giây.
