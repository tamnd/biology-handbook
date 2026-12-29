---
title: Hai bản sao cho biết cái gì đi được
source: content/G2-molecular-biology/10-gene-control-in-bacteria/03-two-copies-tell-what-can-travel.md
source_hash: "5ad24e65"
translator: agent:g2-ch10
reviewed_by: ""
---

Còn một loại thể đột biến cơ định thứ hai. Gene *lacI* của nó lành, vậy mà nó không bao giờ dừng. Thay đổi nằm trong một đoạn DNA ngắn giữa *lacI* và *lacZ*, sát promoter. Không thiếu protein nào. Làm sao phân biệt một cái phanh hỏng với một chỗ bám hỏng?

## Một tế bào có hai bộ

Vi khuẩn có một bản của mỗi gene. Nhưng một số mang thêm một vòng DNA nhỏ, một [[plasmid>|plasmid]], và cái vòng ấy có thể chứa bản thứ hai của một vài gene.

::: definition def:g2-10-partial-diploid (Thể lưỡng bội từng phần) {lean="none: a term of genetics"}
Một **thể lưỡng bội từng phần** là một vi khuẩn mang bản thứ hai của một số gene, phần lớn là trên một vòng DNA thêm, còn mọi gene khác chỉ có một bản.
:::

Bây giờ bạn hỏi được hai câu bằng một tế bào. Hãy đặt gene hỏng trên một DNA và gene lành trên DNA kia. Nếu bản lành sửa được lỗi, thì sản phẩm của nó đi được: nó qua khắp tế bào và làm việc trên DNA kia. Nếu bản lành không sửa được lỗi, thì bộ phận ấy chỉ làm việc trên DNA mà nó nằm. Nửa đầu của điều này bạn đã biết từ Tập G1 với tên [[complementation|sự bổ trợ]].

Ta viết $I^+$ cho *lacI* lành và $I^-$ cho *lacI* hỏng, và cũng thế với $Z$. $O^+$ là đoạn lành gần promoter, còn $O^\mathrm{c}$ là đoạn đã đổi khiến các gene luôn bật. Một gạch chéo ngăn hai DNA của tế bào.

## Điền vào bảng

Đây là việc mà các bản đơn làm. Chữ *bật* nghĩa là có nhiều LacZ, và chữ *tắt* nghĩa là hầu như không có. Không bình nào ở đây có glucose.

| Dòng | Các gene | Không có chất cảm ứng | Có chất cảm ứng |
| --- | --- | --- | --- |
| 1 | $I^+\,O^+\,Z^+$ | tắt | bật |
| 2 | $I^-\,O^+\,Z^+$ | bật | bật |
| 3 | $I^+\,O^\mathrm{c}\,Z^+$ | bật | bật |
| 4 | $I^+\,O^+\,Z^-$ | tắt | tắt |

Và đây là các tế bào có hai DNA. Hãy chép bảng ra giấy và điền tám ô trống trước khi đọc tiếp. Hai quy tắc là đủ. Một protein LacI đi tới cả hai DNA. Đoạn $O$ chỉ tác động lên các gene nằm cạnh nó trên chính DNA của nó.

| Dòng | DNA thứ nhất | DNA thứ hai | Không có chất cảm ứng | Có chất cảm ứng |
| --- | --- | --- | --- | --- |
| 5 | $I^-\,O^+\,Z^+$ | $I^+\,O^+\,Z^-$ | ? | ? |
| 6 | $I^+\,O^\mathrm{c}\,Z^+$ | $I^+\,O^+\,Z^-$ | ? | ? |
| 7 | $I^+\,O^\mathrm{c}\,Z^-$ | $I^+\,O^+\,Z^+$ | ? | ? |
| 8 | $I^-\,O^\mathrm{c}\,Z^-$ | $I^+\,O^+\,Z^+$ | ? | ? |

::: check chk:g2-10-logic-table
1. Hãy điền các dòng 5 đến 8.
2. Dòng nào cho thấy LacI đi được?
3. Hai dòng nào cùng nhau cho thấy $O$ không đi được?
:::

@fig:g2-10-partial-diploid cho thấy dòng 5 và dòng 6. Ở dòng 5, *lacI* lành trên DNA thứ hai làm ra protein ức chế cho cả hai, nên tế bào lại dừng khi hết lactose. Đó là câu trả lời cho tiên đoán thứ nhất của bạn. Trong di truyền học, ta nói $I^+$ [[dominant|trội]] so với $I^-$.

::: figure fig:g2-10-partial-diploid {fig=g2-10-partial-diploid width=1 alt="Hai tế bào, mỗi tế bào có hai vạch DNA. Tế bào trái: DNA trên có gene I bị gạch chéo, DNA dưới có gene I lành. Các protein ức chế từ DNA dưới ngồi trên operator của cả hai, và cả hai mũi tên đều là đứt nét. Tế bào phải: operator của DNA trên đã đổi và để trống dù có protein ức chế, và một mũi tên liền dẫn vào gene Z của nó. DNA dưới bị giữ đóng."}
Hai thể lưỡng bội từng phần khi không có chất cảm ứng. Bên trái, dòng 5: một gene *I* lành làm ra protein ức chế cho cả hai DNA. Bên phải, dòng 6: không protein ức chế nào giữ được operator đã đổi, nên *Z* cạnh nó được đọc. Mũi tên đứt nét nghĩa là đóng, và mũi tên liền nghĩa là được đọc.
:::

Ở các dòng 6 và 7 bạn thấy một điều mới. Một $O$ đã đổi giữ cho $Z$ nằm cạnh nó luôn bật, và nó chẳng làm gì với $Z$ trên DNA kia. Nó trội, nhưng chỉ đối với láng giềng của chính nó. Các nhà di truyền học gọi điều này là *trội cis* [@silhavy2016]. Một protein không bao giờ cư xử như thế được, vì protein thì bơi đi. Vậy $O$ không phải là gene của một protein. Nó là một chỗ.

::: definition def:g2-10-operator (Operator) {lean="none: a term of molecular biology"}
Một **operator** là một đoạn DNA ngắn cạnh promoter, nơi một protein ức chế gắn vào.
:::

::: principle prin:g2-10-travel (Cái gì đi và cái gì ở lại) {scope="một tế bào có hai bản của một vùng điều khiển trên hai phân tử DNA tách rời; sản phẩm của gene không bị giữ lại ở nơi nó được làm ra" evidence=ev:g2-10-operator-is-dna}
Một thay đổi trong gene của một protein điều khiển tác động lên mọi bản trong tế bào, và một bản lành của gene ấy có thể bù cho bản đã mất. Một thay đổi ở chỗ mà protein gắn vào chỉ tác động lên các gene trên cùng phân tử DNA.

*Ngoại lệ.* Một số ít protein hiếm hoặc kém bền đến mức chúng làm việc chủ yếu ở gần gene của chính chúng. Và một tiểu đơn vị hỏng có thể làm hỏng cả một protein ghép lẫn, khiến bản lành không giúp được gì.
:::

## Từ một chữ trong bảng tới một đoạn DNA

Năm 1967, Gilbert và Müller-Hill biến chữ $O$ thành một vật.

::: evidence ev:g2-10-operator-is-dna (Operator là DNA)
*Câu hỏi.* Protein ức chế có giữ chính DNA không, và có giữ ở operator không?

*Phương pháp.* Các tác giả làm ra protein ức chế phóng xạ và trộn nó với DNA của một phage mang các gene *lac*. Rồi họ quay hỗn hợp trong máy li tâm. DNA chìm nhanh, còn protein ức chế tự do thì tụt lại [@gilbert1967].

*Đối chứng.* Họ lấy DNA của cùng phage ấy với operator đã đổi, và họ thêm IPTG.

*Kết quả.* Protein ức chế đi xuống cùng DNA có operator lành. DNA có operator đã đổi giữ nó yếu hơn. Khi có IPTG, protein ức chế buông ra.

*Loại trừ.* Rằng protein ức chế cần RNA, một polymerase hay một bộ phận khác của tế bào mới tìm được chỗ của nó. Hỗn hợp chỉ có protein ức chế và DNA.

*Còn bỏ ngỏ.* Điều này không cho thấy việc giữ DNA làm ngừng việc đọc như thế nào.
:::

Sáu năm sau, Gilbert và Allan Maxam đọc được các chữ. Protein ức chế che chở một đoạn khoảng 27 cặp base khỏi một enzyme cắt DNA. Ở giữa đoạn ấy là dãy này [@gilbert1973]:

5'-TGGAATTGTGAGCGGATAACAATT-3'

::: example ex:g2-10-twofold (Một từ đọc gần như giống nhau trên cả hai mạch)
Hãy xoay đoạn này lại và đọc mạch kia từ đầu 5' của chính nó. Mạch thứ nhất mở đầu bằng TGGAATTGTGAGC. Mạch kia mở đầu bằng AATTGTTATCCGC.

*Trượt hai mạch lên nhau.* Đặt AATTGTGAGC của mạch thứ nhất lên AATTGTTATC của mạch thứ hai. Các chữ trùng nhau ở AATTGT, rồi T đứng dưới G, rồi A dưới A, T dưới G, và C dưới C. Vậy 8 trong 10 chữ trùng nhau.

*Ngẫu nhiên thì cho bao nhiêu?* Một phần tư: $10/4 = 2.5$ chữ.

*Điều rút ra.* Operator có hai nửa gần như sinh đôi, mỗi mạch một nửa. Điều đó khớp với một protein có hai nửa giống nhau, mỗi nửa giữ một nửa của từ.
:::

## Protein ức chế trên DNA của nó

Năm 1996, Mitchell Lewis và cộng sự nhìn thấy protein ấy trên DNA trong một tinh thể. @fig:g2-10-repressor-on-dna được vẽ từ các con số của họ. Hai chuỗi giữ một đoạn DNA, mỗi chuỗi đặt một cái đầu nhỏ vào rãnh rộng. Hai chuỗi còn lại giữ một đoạn thứ hai. Ở đầu xa, cả bốn chuỗi được buộc lại với nhau, nên cả khối có hình chữ V, ở đây mũi nhọn hướng lên [@lewis1996].

::: figure fig:g2-10-repressor-on-dna {fig=g2-10-repressor-on-dna width=1 alt="Một protein hình chữ V mũi nhọn hướng lên, vẽ bằng bốn đường gấp khúc dày, hai đường cam đậm và hai đường cam nhạt. Mỗi nhánh của chữ V kết thúc trên một đoạn ngắn của chuỗi xoắn kép tô hai sắc xám xanh, nhìn từ bên cạnh. Hai đoạn DNA cách nhau khoảng 7 nanomét. Một thanh cho biết 5 nanomét."}
Protein ức chế của operon lac trên hai đoạn DNA, vẽ từ vị trí của 1 428 amino acid trong tinh thể [@lewis1996]. Mỗi nhánh của chữ V là một cặp chuỗi và giữ một operator. Đầu 5' của mỗi mạch được đánh dấu.
:::

Vì sao giữ hai đoạn? DNA của *lac* có ba operator. Operator chính là $O_1$. Hai operator yếu hơn, $O_2$ và $O_3$, nằm ở hai bên, cách vài trăm cặp base. Một protein ức chế có thể cùng lúc giữ operator chính và một operator bên, và DNA ở giữa tạo thành một vòng. Khi đó khó mà mất nó: một nhánh tuột ra thì nhánh kia vẫn giữ.

Stefan Oehler và cộng sự lần lượt bỏ từng operator. Thiếu $O_2$ hoặc thiếu $O_3$, protein ức chế chặn các gene kém đi hai đến ba lần. Thiếu cả hai, nó kém đi hơn 50 lần, dù operator chính vẫn còn đó [@oehler1990].

## Toàn bộ công tắc

Bây giờ hãy ghép các bộ phận lại, với @fig:g2-10-lac-switch bên cạnh các bước.

::: mechanism mech:g2-10-lac-switch (Lactose mở ba gene như thế nào) {assumes="no glucose is there"}
1. Không có lactose. Protein ức chế giữ operator và chắn đường của polymerase. Các gene đóng. Thỉnh thoảng protein ức chế tuột ra, và vài phân tử LacZ và LacY được làm ra.
2. Lactose đến. Số ít LacY cho một phần lactose vào, và số ít LacZ biến một phần của nó thành allolactose. Chất cảm ứng này gắn vào protein ức chế, và protein ức chế buông ra.
3. Polymerase đọc *lacZ*, *lacY* và *lacA* thành một RNA thông tin, và các ribosome làm ra ba protein từ đó. Nhiều LacY hơn thì nhiều lactose hơn đi vào.
4. Lactose bị ăn hết. Không còn chất cảm ứng, và protein ức chế lại chiếm operator. RNA thông tin cũ rã ra trong vòng vài phút, còn enzyme loãng dần khi các tế bào lớn lên và phân chia.

::: figure fig:g2-10-lac-switch {fig=g2-10-lac-switch width=1 alt="Bốn khung, mỗi khung có một vạch DNA với promoter, operator O và các gene Z, Y và A. Khung a: một protein ức chế ngồi trên O, và một mũi tên đứt nét đứng ở chỗ bắt đầu. Khung b: những chấm nhỏ là chất cảm ứng lấp đầy protein ức chế, và nó đã rời DNA. Khung c: một polymerase màu mận đọc dọc theo các gene, phía sau là một RNA thông tin uốn lượn. Khung d: protein ức chế lại ngồi trên O, và những mẩu RNA thông tin ngắn nằm quanh đó."}
Operon *lac* khi không có glucose. (a) Không có lactose. (b) Chất cảm ứng gắn vào, và protein ức chế buông ra. (c) Các gene được đọc. (d) Lactose đã hết. Đây là hình vẽ và không đúng tỉ lệ: một protein ức chế được vẽ thành một cặp chuỗi, và P là promoter.
:::
:::

Bước 3 nuôi bước 2: nhiều protein mang hơn đem vào nhiều chất cảm ứng hơn. @sec:how-much-message-and-for-how-long cho thấy điều này làm gì với một tế bào đơn lẻ.

::: check chk:g2-10-new-mutant
Một thể đột biến mới không bao giờ làm ra LacZ, có IPTG cũng không. Bạn thêm một DNA mang $I^+\,O^+\,Z^+$, và tế bào vẫn không làm ra. Gene *lacI* của thể đột biến này có thể hỏng ở điểm nào?
:::
