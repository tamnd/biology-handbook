---
title: Bao nhiêu RNA thông tin, và trong bao lâu
source: content/G2-molecular-biology/10-gene-control-in-bacteria/05-how-much-message-and-for-how-long.md
source_hash: "3001c286"
translator: agent:g2-ch10
reviewed_by: ""
---

Công tắc chỉ nói bật hay tắt. Tế bào thì cần một lượng. Năm 2010, Yuichi Taniguchi và cộng sự đếm RNA thông tin trong từng tế bào *E. coli*, mỗi phân tử là một chấm sáng. Họ lấy 137 gene được đọc nhiều. Các trung bình nằm từ 0,05 đến 5 bản RNA thông tin trong một tế bào [@taniguchi2010]. Trung bình 0,05 nghĩa là vào một lúc bất kì, chỉ khoảng một tế bào trong hai mươi tế bào có một bản.

Những con số nhỏ như thế có được vì RNA thông tin không tồn tại lâu. Và cũng vì thế mà tế bào đổi ý được trong vòng vài phút.

## Đến và đi

Hãy nghĩ tới một bồn tắm mở cả vòi lẫn lỗ thoát. Nước càng cao thì chảy ra càng nhanh. Sau một lúc, lượng đi bằng lượng đến, và mức nước đứng yên. RNA thông tin cũng cư xử như vậy.

Gọi $m$ là số bản trong một tế bào. Gene cho $s$ bản mới mỗi phút. Mỗi bản có cùng một khả năng bị phá huỷ trong mỗi phút, dù cũ hay mới. Vậy phần mất đi là $k$ nhân $m$, trong đó $k$ là hằng số phân rã. Sự thay đổi của $m$ theo thời gian là phần đến trừ phần đi: $s - k\,m$.

::: proposition prop:g2-10-steady-message (Mức của một RNA thông tin)
Cho $s$ và $k$ lớn hơn không và không đổi, cho $m_0 \ge 0$ là số bản ở thời điểm không, và cho $m$ thay đổi với tốc độ $s - k\,m$. Khi đó
$$ m(t) = \frac{s}{k} + \left(m_0 - \frac{s}{k}\right) \mathrm{e}^{-k t}. $$
Vậy theo thời gian, $m$ tới gần $s/k$ bao nhiêu cũng được, dù $m_0$ là bao nhiêu. Nếu việc tổng hợp dừng vào lúc đang có một số bản, thì một nửa số ấy còn lại sau $t_{1/2} = \ln 2/k$.
:::

::: proof
Hãy nhìn khoảng cách tới mức $s/k$ và gọi nó là $d = m - s/k$. Vì $s/k$ không đổi, $d$ thay đổi với cùng tốc độ như $m$. Tốc độ ấy là $s - k\,m = -k\,(m - s/k) = -k\,d$. Bây giờ xét tích $d\,\mathrm{e}^{k t}$. Theo quy tắc đạo hàm của tích, nó thay đổi với tốc độ $-k\,d\,\mathrm{e}^{k t} + d\,k\,\mathrm{e}^{k t} = 0$. Vậy nó giữ nguyên giá trị ở thời điểm không, tức $m_0 - s/k$. Khi đó $d = (m_0 - s/k)\,\mathrm{e}^{-k t}$, và điều này cho công thức của $m$. Vì $k$ lớn hơn không, thừa số cuối xuống dưới mọi số nhỏ, nên $m$ tiến tới $s/k$. Nếu việc tổng hợp dừng, đặt $s = 0$ và tính thời gian từ lúc ấy: $m = m_0\,\mathrm{e}^{-k t}$. Một nửa số bản còn lại khi $\mathrm{e}^{-k t} = 1/2$, và đó là lúc $t = \ln 2/k$.
:::

Đây là phép đếm, chưa phải hoá học. Rằng việc tổng hợp đều đặn, và rằng một bản có cùng khả năng bị phá huỷ ở mọi tuổi, là những khẳng định về tế bào. Chỉ các phép đo mới nâng đỡ được chúng.

Hai bài học ẩn trong công thức, và @fig:g2-10-message-level cho thấy chúng. *Mức* phụ thuộc cả hai con số, $s$ và $k$. *Thời gian* để tới mức ấy chỉ phụ thuộc $k$. Một RNA thông tin sống ngắn thì tốn hơn, vì phần lớn các bản được làm ra để bỏ đi. Đổi lại, mức của nó theo kịp công tắc rất nhanh.

::: figure fig:g2-10-message-level {fig=g2-10-message-level width=1 alt="Hai đường cong của số bản RNA thông tin, từ 0 đến 10, theo phút, từ 0 đến 40. Các gene mở ở 0 và đóng ở 20. Đường có thời gian bán huỷ 2 phút đạt 10 trong vòng mười phút và xuống gần như không còn gì ở phút 30. Đường có thời gian bán huỷ 6 phút lên chậm tới 9, rồi xuống chậm, còn 1 bản ở phút 40."}
Hai RNA thông tin có cùng mức ổn định 10 bản, tính bằng công thức của mệnh đề. Các gene mở ở phút 0 và đóng ở phút 20. RNA thông tin sống ngắn theo sát công tắc hơn.
:::

Đó là câu trả lời cho tiên đoán thứ hai của bạn. Cùng một RNA thông tin về nhất trong cả hai cuộc đua. Loại có thời gian bán huỷ hai phút đã lên nhanh hơn, và nó cũng xuống nhanh hơn.

::: example ex:g2-10-from-half-life-to-synthesis (Từ thời gian bán huỷ tới công việc của một gene)
Một RNA thông tin đứng ở mức 5 bản trong một tế bào, và thời gian bán huỷ của nó là \qty{2}{min}. (Các con số đặt ra, có độ lớn thường gặp.)

*Hằng số phân rã.* $k = 0.693/\qty{2}{min} = \qty{0.3465}{min^{-1}}$.

*Việc tổng hợp.* Ở mức ổn định, phần đến bằng phần đi: $s = \qty{0.3465}{min^{-1}} \times 5 = \qty{1.73}{min^{-1}}$, vậy 1,73 bản mỗi phút, hay cứ $60/1.73 = 34.7$ giây một bản.

*Sau khi đóng công tắc.* Mười phút sau khi các gene đóng, năm thời gian bán huỷ đã qua. Còn lại $5/2^{5} = 0.156$ bản. Đó là một số trung bình, còn các bản sinh ra và mất đi một cách ngẫu nhiên. Vì thế khoảng một trong bảy tế bào vẫn còn bản, và một vài tế bào trong số đó còn hai bản.
:::

::: simulation sim:g2-10-mrna (Một RNA thông tin, từng bản một) {sim=mrna}
Chương trình `mrna` theo dõi các bản của một RNA thông tin trong 5 000 tế bào, từng bản một. Gene mở trong 30 phút rồi đóng. Các bản mới đến ngẫu nhiên, trung bình 1,73 bản mỗi phút, và thời gian bán huỷ là 2 phút. Đó là các con số đặt ra của @ex:g2-10-from-half-life-to-synthesis. Khi gene đóng, một tế bào có trung bình 4,99 bản, và $s/k$ cũng là 4,99. Một nửa số bản ấy mất đi sau 2,02 phút, gần với $\ln 2/k$. Một bản sống trung bình 2,89 phút, tức là $1/k$. Một tế bào riêng lẻ thì kém yên ổn hơn nhiều: tế bào đầu tiên có 9 bản ở phút 18 và 5 bản ở phút 20. Mười phút sau khi gene đóng, 85,5 phần trăm số tế bào không còn bản nào. Diễn biến nằm trong `sims/G2/mrna/out/`, và số mầm là 20270101.

*Điều nó bỏ qua.* Nhiều gene thật làm RNA thông tin thành từng đợt, và khi ấy các tế bào khác nhau nhiều hơn ở đây. Các tế bào không lớn lên và không phân chia, trong khi việc ấy sẽ pha loãng các bản. Một bản hoặc có trọn vẹn hoặc không có, và không polymerase hay ribosome nào cần thời gian để chạy dọc theo nó.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./G2/mrna -halflife 10 -synthesis 0.346 -close 100 -end 150`. Mức ổn định vẫn như cũ. Nhưng sau 12 phút, một tế bào có 2,86 bản, còn với gene đầu tiên là 4,89. Sau đó hãy chạy với `-synthesis 0.173`, một phần mười của con số đầu. Hãy tính mức ổn định trước khi xem. Bao nhiêu tế bào không có bản nào khi gene đóng?
:::

## RNA thông tin thật tồn tại bao lâu?

Muốn biết một thứ bị phá huỷ nhanh đến đâu, hãy chặn việc làm ra nó rồi quan sát. Thuốc rifampicin làm việc này. Nó ngăn RNA polymerase khởi đầu những RNA thông tin mới, còn những polymerase đang chạy thì chạy cho xong.

::: evidence ev:g2-10-messages-are-short-lived (Đời sống của hàng nghìn RNA thông tin)
*Câu hỏi.* RNA thông tin của *E. coli* tồn tại bao lâu, và có phải thời gian ấy quyết định mỗi loại có bao nhiêu không?

*Phương pháp.* Huiyi Chen và cộng sự thêm rifampicin vào các tế bào đang lớn trong nước dùng ở \qty{30}{°C}. Họ lấy mẫu từng phút một và đếm các mảnh của mỗi RNA thông tin bằng giải trình tự [@chen2015].

*Đối chứng.* Những polymerase đang chạy vẫn nối thêm vào đuôi các RNA thông tin dài. Các tác giả theo dõi làn sóng của những polymerase cuối cùng dọc mỗi gene, để không nhầm mảnh mới với mảnh cũ.

*Kết quả.* Trung vị của thời gian sống là \qty{2.8}{min} với 847 RNA thông tin khi tế bào lớn nhanh, và \qty{4.6}{min} với 1 259 RNA thông tin khi sinh trưởng đã dừng. Đây là các giá trị đã đính chính [@chen2015b]. Khác biệt về tổng hợp giải thích khoảng hai phần ba khác biệt về mức giữa các gene, còn khác biệt về phân rã chỉ khoảng 7 phần trăm.

*Loại trừ.* Rằng một gene có nhiều RNA thông tin chủ yếu vì RNA thông tin ấy tồn tại lâu hơn.

*Còn bỏ ngỏ.* Tế bào có rifampicin là tế bào ốm. Sự phân rã ở tế bào khoẻ có thể khác.
:::

Các con số có một cái bẫy bên trong. *Thời gian sống* là thời gian trung bình mà một bản tồn tại. Thời gian bán huỷ là thời gian tới khi một nửa đã mất. Nhiều bản mất sớm và một ít sống lâu, nên trung bình dài hơn.

::: example ex:g2-10-lifetime-or-half-life (Thời gian sống hay thời gian bán huỷ?)
Thời gian sống trung bình là $1/k$, và thời gian bán huỷ là $0.693/k$. Vậy thời gian bán huỷ bằng 0,693 lần thời gian sống.

*Chen và cộng sự.* $0.693 \times 2.8 = 1.94$ phút khi lớn nhanh, và $0.693 \times 4.6 = 3.19$ phút khi sinh trưởng đã dừng.

*Một nghiên cứu khác.* Jonathan Bernstein và cộng sự dùng các giọt DNA trên kính thay cho giải trình tự. Cũng ở \qty{30}{°C} trong nước dùng, họ tìm ra trung vị của thời gian bán huỷ là \qty{4.7}{min} [@bernstein2002]. Tức là dài gấp $4.7/1.94 = 2.4$ lần.
:::

Hai nghiên cứu cẩn thận về cùng một vi khuẩn chênh nhau hơn hai lần, và chúng tôi không biết vì sao. Vậy hãy giữ lấy bậc độ lớn: vài phút, từ khoảng hai đến khoảng tám phút cho phần lớn RNA thông tin. Đừng tin chữ số thứ hai.

Trong cùng nghiên cứu ấy, polymerase chạy khoảng 25 chữ mỗi giây. Gene *lacZ* có $1024 \times 3 = 3072$ chữ cho các amino acid của nó, nên phải mất $3072/25 = 123$ giây mới đọc xong. Ở 88 trong 263 RNA thông tin mà người ta phán đoán được, đầu trước đã bị phá huỷ khi đầu cuối còn chưa làm xong [@chen2015]. Việc này chỉ ổn vì ở vi khuẩn, ribosome bắt đầu làm việc trên một RNA thông tin khi nó còn đang dài ra.

Protein thì ở lại lâu hơn nhiều. Khi RNA thông tin đã hết, LacZ trong tế bào chủ yếu loãng đi do sinh trưởng: mỗi lần phân chia để lại một nửa cho mỗi tế bào con. Vậy các gene đóng trong vòng vài phút, còn enzyme nhạt dần qua các thế hệ.

## Một tế bào không phải là trung bình

Chín protein ức chế, vài RNA thông tin: với những con số như thế, sự ngẫu nhiên có trọng lượng. Paul Choi và cộng sự làm cho LacY phát sáng và quan sát từng tế bào khi không có chất cảm ứng. Thỉnh thoảng protein ức chế buông operator chính ra trong khoảnh khắc, còn nhánh kia vẫn giữ. Một RNA thông tin lọt ra, và tế bào có một đợt nhỏ LacY, phần lớn dưới mười phân tử. Hiếm khi, một protein ức chế mất cả hai chỗ giữ, và phải vài phút mới có một protein tìm được đường về. Khi đó hàng trăm LacY được làm ra [@choi2008].

LacY đem vào thêm chất cảm ứng. Dưới khoảng 375 phân tử LacY, tế bào rơi trở lại. Trên mức ấy, nó kéo vào nhiều chất cảm ứng đến mức các gene cứ mở. Vậy ở một liều vừa của một chất cảm ứng mà LacY bơm vào, bạn không có những tế bào bật một nửa. Bạn có một hỗn hợp gồm những tế bào bật hẳn và những tế bào tắt [@choi2008]. Aaron Novick và Milton Weiner đã tìm ra kiểu trả lời tất cả hoặc không có gì này từ năm 1957 [@novick1957].

Trung bình của một bình không cho thấy điều đó. Bạn phải nhìn từng tế bào một.

::: check chk:g2-10-tenfold-reading
Một thay đổi trong promoter khiến một gene được đọc nhiều gấp mười lần. Điều gì xảy ra với mức ổn định của RNA thông tin, với thời gian bán huỷ của nó, và với thời gian để đạt một nửa mức mới?
:::
