---
title: Bắt đầu, dài ra và dừng
source: content/G2-molecular-biology/05-transcription/05-start-grow-and-stop.md
source_hash: "816b098a"
translator: agent:g2-ch05
reviewed_by: ""
---

Hãy lấy một phân tử RNA polymerase và giữ chặt nó. Kéo nhẹ sợi DNA chạy qua nó, và đo xem nó đứng ở đâu, chính xác tới khoảng bề rộng của một nguyên tử. Năm 2005, Elio Abbondanzieri và cộng sự làm điều này với ánh sáng hội tụ làm bàn tay giữ. Enzyme không trượt đều. Nó đi từng bước giật \qty{0.37}{nm}, thêm bớt 0,06 [@abbondanzieri2005]. Trong phạm vi sai số, đó là khoảng cách từ một cặp base tới cặp kế tiếp, \qty{0.34}{nm}.

Vậy enzyme bước từ cặp này sang cặp khác, mỗi bước một đơn vị RNA. @fig:g2-05-strip theo nó từ promoter tới cuối một gene.

## Sáu bước

::: mechanism mech:g2-05-six-steps (Một gene được phiên mã)
1. **Tìm.** Polymerase có sigma trượt và nhảy dọc theo DNA rồi dừng ở nơi các hộp khớp. DNA còn đóng.
2. **Mở.** Hai mạch rời nhau từ hộp -10 tới vài chữ sau chỗ bắt đầu. Mạch khuôn trượt vào trung tâm hoạt động. Nhiên liệu cho việc này không phải là ATP. Nhiều chỗ chạm giữa protein và DNA trả công cho nó.
3. **Khởi đầu hụt.** Hai đơn vị bắt cặp với mạch khuôn và được nối lại. RNA dài ra, nhưng enzyme vẫn giữ các hộp. Phần nhiều nó buông một RNA ngắn ra rồi bắt đầu lại.
4. **Rời đi.** Một RNA dài đủ mức. Sự bám vào promoter đứt, và enzyme đi tiếp. Sigma rơi khỏi, ngay lúc ấy hoặc muộn hơn một chút.
5. **Dài ra.** Chỗ mở đi cùng enzyme. Ở phía trước hai mạch rời nhau, ở phía sau chúng đóng lại, và RNA đi ra qua một kênh.
6. **Dừng.** Ở một trình tự nhất định, enzyme đứng lại, RNA tuột ra, và DNA đóng lại.

::: figure fig:g2-05-strip {fig=g2-05-strip width=1 alt="Sáu hàng, hàng này dưới hàng kia, mỗi hàng có cùng một DNA màu xanh lam. Hàng 1, tìm: một polymerase màu tím mận có sigma sẫm ngồi trên hai hộp nhạt, DNA còn đóng. Hàng 2, mở: hai mạch rời nhau ở chỗ bắt đầu. Hàng 3, khởi đầu hụt: hai mẩu cam rất ngắn rơi ra. Hàng 4, rời đi: polymerase đi sang phải với một RNA dài hơn, và sigma ở lại. Hàng 5, dài ra: nó ở xa hơn về bên phải với một RNA dài. Hàng 6, dừng: RNA có một kẹp tóc nhỏ ở cuối và đã tự do, và DNA đã đóng."}
Từ lần chạm đầu tiên tới chữ cuối cùng. Đây là hình vẽ, không theo tỉ lệ. Một gene thật dài hơn polymerase nhiều lần.
:::
:::

## Chỗ mở

::: definition def:g2-05-bubble (Bóng phiên mã) {lean="none: a term of molecular biology"}
**Bóng phiên mã** là đoạn DNA ngắn bên trong một RNA polymerase mà ở đó hai mạch rời nhau.
:::

Trong một cấu trúc của enzyme *E. coli* tại một promoter, bóng dài 14 chữ [@zuo2015]. Trong bóng, đầu cuối của RNA bắt cặp với mạch khuôn. Chuỗi xoắn gồm RNA và DNA này chỉ có tám hay chín cặp, và Evgeny Nudler cùng cộng sự cho thấy nó giữ cả cỗ máy lại với nhau [@nudler1997]. Khi nó yếu, enzyme dễ buông ra.

## Vì sao nhiều khởi đầu hụt thế?

Ở bước thứ ba, phía trước của enzyme đi tiếp dọc theo mạch khuôn, còn phía sau không rời promoter. Phần DNA ở giữa phải đi đâu đó. Andrey Revyakin và cộng sự quan sát từng phân tử đơn lẻ và thấy enzyme đứng tại chỗ và *kéo DNA vào*, như một người đánh cá kéo dây [@revyakin2006]. Bóng lớn dần, và các mạch lỏng bị dồn lại bên trong. Điều này tích một sức căng. Hoặc RNA ngắn rơi ra và DNA bật trở lại, hoặc sự bám vào các hộp đứt và enzyme được tự do. Scott Goldman và cộng sự thấy rằng các RNA ngắn, dài 2 đến 15 đơn vị, cũng được làm ra trong vi khuẩn sống, chứ không chỉ trong ống nghiệm [@goldman2009].

## Nó đi nhanh đến mức nào?

Manlu Zhu và cộng sự đo thời gian từ lúc một gene được gọi tới bản tin hoàn chỉnh đầu tiên của nó. Với *lacZ* trong tế bào *E. coli* K-12 trên glucose ở \qty{37}{°C}, họ tìm ra 47,7 chữ mỗi giây [@zhu2019]. Khi thức ăn nghèo đến mức tế bào lớn với tốc độ chậm nhất của nghiên cứu, con số là 25,8. Một mẩu RNA của chính ribosome, thứ mà không ribosome nào đọc, được làm ra nhanh gần gấp đôi so với hai bản tin [@vogel1994].

::: example ex:g2-05-time-for-lacz (Một bản tin mất bao lâu?)
Protein LacZ có 1 024 amino acid. Phần gene mã hoá chúng có $1024 \times 3 = 3072$ chữ.

*Trên glucose.* $3072/47.7 = 64.4$ giây.

*Trong thức ăn nghèo nhất.* $3072/25.8 = 119$ giây.

*Ribosome theo sau.* Trong cùng những tế bào ấy trên glucose, một ribosome nối 16,0 amino acid mỗi giây. Nó cần $1024/16.0 = 64$ giây.
:::

Polymerase và ribosome đi qua gene với cùng một nhịp. Có thể là ngẫu nhiên không?

## Ribosome theo sát gót polymerase

Năm 1970, Oscar Miller, Barbara Hamkalo và Charles Thomas mở những tế bào *E. coli* mỏng manh nhẹ tay đến mức DNA tràn ra cùng mọi thứ treo trên nó. Trong kính hiển vi điện tử, họ thấy những sợi mảnh có nhánh bên. Sợi là DNA. Các nhánh là bản tin, còn buộc vào DNA và xâu đầy ribosome, và chúng dài dần dọc theo gene [@miller1970].

Một bản tin dài ra từ đầu 5', và ribosome bắt đầu ở gần đầu 5'. Vậy trong một vi khuẩn, nơi không có vách nào chắn giữa, ribosome có thể bắt đầu khi phần còn lại của bản tin chưa được làm ra. Sergey Proshkin và cộng sự thấy rằng ribosome đầu tiên giữ nhịp [@proshkin2010]. Polymerase hay đứng lại và tuột lùi vài chữ. Một ribosome ở sát phía sau không để chỗ cho nó tuột lùi. Khi các ribosome bị làm chậm, polymerase cũng chậm lại.

Trong một tế bào có nhân thì không làm thế được: bản tin được làm trong nhân và được dùng ở ngoài nhân.

## Làm sao nó biết phải dừng ở đâu

Nó không biết. Có thứ gì đó trong RNA làm nó đứng lại. @fig:g2-05-terminator cho thấy đoạn cuối bản tin của *lpp*. Hãy đọc các chữ từ đầu 5'. Sau AUGGCGCAC là ba chữ, rồi tới GUGCGCCAU. Từ thứ hai là từ thứ nhất đọc ngược, với mỗi chữ đổi thành bạn ghép của nó. Vậy RNA có thể gập lại trên chính nó và bắt cặp. Hình ấy gọi là *kẹp tóc*, có một *thân* và một *vòng*. Sau nó là một dãy U.

::: figure fig:g2-05-terminator {fig=g2-05-terminator width=1 alt="Phần a: các base có chữ của một RNA. Từ đầu 5', các chữ AAAA dẫn tới một thân gồm chín cặp, AUGGCGCAC đi lên ở bên trái và GUGCGCCAU đi xuống ở bên phải, với vòng AUU trên đỉnh. Sau thân là bảy chữ U tới đầu 3'. Phần b, hai hình nhỏ. Bên trên, một polymerase màu tím mận trên DNA mở với một RNA màu cam mà phần cuối bắt cặp với mạch dưới. Bên dưới, một kẹp tóc đã hình thành ở phía sau polymerase, DNA đang đóng lại, và một mũi tên cho thấy RNA rời đi."}
(a) Những chữ cuối của bản tin *lpp*, từ hệ gene của K-12. Số chữ U ở cuối có thể khác nhau giữa các phân tử. (b) Kẹp tóc làm gì với polymerase. Đây là hình vẽ, không theo tỉ lệ.
:::

::: definition def:g2-05-terminator (Vùng kết thúc phiên mã) {lean="none: a term of molecular biology"}
**Vùng kết thúc phiên mã** là một đoạn DNA ở cuối một gene, hoặc cuối một nhóm gene, nơi RNA polymerase dừng và buông RNA ra. Nó tác động qua chính RNA đã được làm từ nó.
:::

Ivan Gusarov và Nudler tách các bước cuối ra từng bước một [@gusarov1999].

1. Dãy U làm enzyme tạm dừng. Cặp U với A của mạch khuôn là cặp yếu nhất trong mọi cặp ở đây.
2. Quãng dừng cho kẹp tóc thời gian để khép lại. Nó hình thành ở miệng kênh RNA và thò vào trong kênh.
3. Kẹp tóc khép lại giật đứt bốn hay năm cặp đầu tiên trong tám hay chín cặp đang giữ RNA.
4. Còn lại là vài cặp U với A yếu. RNA tuột ra.

Cần cả hai phần. Keith Wilson và Peter von Hippel thấy rằng một kẹp tóc bền với quá ít U theo sau không kết thúc RNA tốt, và một dãy U với một kẹp tóc yếu cũng vậy [@wilson1995].

*E. coli* có một cách thứ hai. Jeffrey Roberts, trong cùng căn phòng nơi sigma được tìm ra, gặp một protein kết thúc các bản tin và đặt tên nó là rho [@roberts1969]. Rho nắm lấy một RNA không có ribosome nào ngồi trên, chạy theo polymerase với ATP làm nhiên liệu, và lấy RNA đi. Vậy một bản tin không ai dịch mã thường bị cắt cụt.

::: misconception mis:g2-05-stop-codon-stops (Codon dừng làm bản tin kết thúc)
Cả hai đều là chỗ hết, nên người ta lẫn chúng. Codon dừng làm hết *protein*, và ribosome buông ra ở đó. Polymerase chạy qua nó mà không để ý (@sec:start-grow-and-stop). Ở *lpp*, từ mã hoá cuối cùng hết ở vị trí 272, codon dừng theo sau, và bản tin đi tiếp gần 50 chữ nữa tới vùng kết thúc của nó.
:::

::: check chk:g2-05-bubble-back
Hai mạch DNA rời nhau ở chỗ nào của gene khi polymerase đang ở giữa gene? Chỗ mở ở promoter đã ra sao?
:::

::: check chk:g2-05-no-hairpin
Một đột biến đổi bốn chữ ở nửa bên phải của thân trong vùng kết thúc *lpp*. Bạn chờ đợi điều gì? Đột biến thứ hai nào có thể sửa lại nó?
:::

::: check chk:g2-05-ribosome-first
Một loại thuốc làm các ribosome trên bản tin dừng ngay lập tức. Hãy nêu hai điều có thể xảy ra với polymerase ở phía trước chúng.
:::
