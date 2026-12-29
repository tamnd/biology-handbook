---
title: Những chuỗi dừng sớm
source: content/F7-laboratory-methods/11-reading-the-order/01-chains-that-stop-early.md
source_hash: "1e9c0e99"
translator: agent:f7-ch11
reviewed_by: ""
---

Một tờ phim năm 1977 cho thấy bốn cột vạch tối, như một cái thang mất gần hết các bậc. Một người ngồi trước nó với cây thước, bắt đầu từ dưới cùng và đọc to từng chữ: A, T, G, T, C. Người thứ hai ghi lại. Khoảng năm 1980, việc đọc DNA nghe như thế.

Tờ phim được làm bằng phương pháp của Frederick Sanger, Alan Coulson và cộng sự [@sanger1977]. Phương pháp dựa trên hai điều bạn đã biết. Bản gel xếp các chuỗi đơn DNA theo độ dài, và trong một bản gel dài và mỏng, hai chuỗi vẫn tách nhau dù chỉ khác một chữ (Chương 7, Điện di trên gel). Còn enzyme chép thì dựng một chuỗi mới dọc theo chuỗi cũ, từng chữ một, và bắt đầu từ một đoạn ngắn gọi là đoạn mồi (Chương 9, Nhân bản DNA). Chuỗi cũ là *mạch khuôn*.

## Một chữ kết thúc cả chuỗi

Chuỗi đang dài ra có một cái móc ở đầu, một nhóm hydroxyl trên carbon 3 của phân tử đường cuối cùng. Chữ tiếp theo được buộc vào cái móc này. Bây giờ hãy lấy một chữ mà đường của nó đã mất cái móc. Enzyme vẫn đặt nó vào được, nhưng không gì buộc vào nó được nữa, và chuỗi kết thúc ở đó. Viên gạch như thế là một *chữ dừng*.

Hãy lấy một ống có mạch khuôn, đoạn mồi, enzyme và cả bốn chữ thường. Thêm một phần nhỏ chữ dừng của một loại, chẳng hạn T. Giờ mỗi chữ T là một lần rút thăm nhỏ. Phần lớn các lần, enzyme lấy một chữ T thường và đi tiếp. Thỉnh thoảng nó lấy một chữ T dừng, và chuỗi thế là xong. Vì vậy ống đầy những chuỗi có nhiều độ dài, và *chuỗi nào cũng kết thúc ở một chữ T*. @fig:f7-11-four-lanes (a) cho thấy bốn chuỗi như thế.

Độ dài của các chuỗi này là các chỗ có chữ T. Hãy làm như vậy trong ba ống nữa với chữ dừng của A, C và G, và bạn có chỗ của mọi chữ.

::: definition def:f7-11-sanger (Giải trình tự Sanger) {lean="none: a term of laboratory practice"}
**Giải trình tự Sanger** đọc thứ tự các chữ trong DNA từ độ dài của những bản chép kết thúc ở các chữ đã biết. Các bản chép đều bắt đầu ở cùng một đoạn mồi, mỗi bản bị một chữ dừng kết thúc, và bản gel xếp chúng theo độ dài.
:::

::: figure fig:f7-11-four-lanes {fig=f7-11-four-lanes width=1 alt="Phần (a), ống có chữ dừng của T. Một mạch khuôn màu xanh với các chữ T A C A G A A A T. Bên dưới là bốn mạch mới màu cam dài dần. Mỗi mạch bắt đầu với cùng một đoạn mồi và kết thúc bằng một chữ T trong khung. Phần (b), một bản gel có bốn làn A, C, G và T và mười tám vạch, mỗi độ cao một vạch. Đọc từ dưới lên, các làn cho A T G T C T T T A T C T T C A A A G."}
Đọc bằng cách dừng. (a) Bốn chuỗi từ ống có chữ dừng của T; chuỗi nào cũng kết thúc ở một chữ T trong khung. (b) Bản gel với các chuỗi của cả bốn ống, do một chương trình vẽ từ phần đầu của gene mã hoá enzyme Pgk1 ở nấm men [@ensemblf7ch11]. Mũi tên chỉ hướng đi của người đọc.
:::

## Người đọc đi lên

::: example ex:f7-11-read-the-gel (Đọc những chữ đầu tiên)
Hãy nhìn @fig:f7-11-four-lanes (b). Các chuỗi xuất phát ở đầu trên của bản gel và chạy xuống. Chuỗi ngắn nhất chạy xa nhất, nên vạch thấp nhất là chuỗi đã dừng đầu tiên.

Nó nằm ở làn A. Vậy chữ đầu tiên sau đoạn mồi là A. Vạch kế trên ở làn T, vạch thứ ba ở làn G. Rồi đến T, C, T, T, T. Phần đầu đọc là ATGTCTTT.

Ở mỗi độ cao có một vạch, trong một làn. Đó là chỗ phương pháp tự kiểm tra mình. Mỗi độ dài chỉ có thể kết thúc bằng một chữ.
:::

Bạn vừa đọc mạch *mới*. Mạch khuôn mang các chữ bắt cặp. Vì thế cả hai đều được vẽ trong hình: dưới mạch khuôn T, A, C, chuỗi mới có A, T, G.

Bạn đọc lên cao được đến đâu? Hai điều đặt ra giới hạn. Điều thứ nhất là việc rút thăm.

::: example ex:f7-11-chains-that-pass (Những chuỗi qua được)
Giả sử ở mỗi chữ T, cứ 100 chuỗi thì một chuỗi nhận một chữ dừng (tỉ lệ tự đặt). Sau 100 chữ T còn bao nhiêu chuỗi đang dài ra?

Ở mỗi chữ T, 99 trong 100 chuỗi đi tiếp. Vậy phần qua được 100 chữ T là
$$ 0.99^{100} = 0.366 $$
tức là khoảng 37 trong 100. Nếu cứ 10 chuỗi có một lần dừng thì phần ấy là $0.9^{100} = 0.0000266$, chưa đến 3 trong 100 000. Các vạch ở xa sẽ trống.
:::

Vậy chữ dừng phải ít. Nếu quá ít, các vạch ở gần lại nhạt. Giới hạn kia là chính bản gel. Càng lên cao các vạch càng sát nhau, vì chuỗi 400 chữ và chuỗi 401 chữ khác nhau rất ít.

## Cái gì được đo, và cái gì được giả định

*Cái gì được đo?* Quãng đường mà các chuỗi đã chạy, trong bốn làn. Các chữ là một kết luận rút ra từ đó. *Cái gì được giả định?* Rằng mọi chuỗi bắt đầu ở cùng một đoạn mồi, rằng mọi mạch khuôn trong ống đều giống nhau, và rằng một chuỗi ở làn T đã kết thúc ở một chữ T dừng.

*Nó hỏng ra sao?* Enzyme có thể rời mạch khuôn ở một chỗ khó, trước khi gặp chữ dừng. Những chuỗi ấy có cùng độ dài trong cả bốn ống, nên ở một độ cao cả bốn làn đều có vạch. Nếu trong ống có hai loại mạch khuôn, thì ở nhiều độ cao có hai làn cùng có vạch. Cả hai đều phá quy tắc "mỗi độ cao một vạch", và người đọc nhìn ra điều đó.

*Một người đọc cẩn thận đòi xem gì?* Mạch kia. Hai lần đọc phải khớp nhau. Và họ đòi một DNA đã biết, được xử lí theo cùng một cách. Các tác giả năm 1977 làm việc với DNA của một virus nhỏ của vi khuẩn, phiX174 [@sanger1977]. Thứ tự khoảng 5 375 chữ của nó đã được đọc trước đó ít lâu trong nhóm của Sanger, bằng một phương pháp cũ hơn [@sanger1977phix]. Vậy là có một thứ tự để so.

::: check chk:f7-11-lane-g-empty
Trên một bản gel, làn G không có vạch nào từ dưới lên trên. Ba làn kia trông bình thường, và ở một số độ cao không làn nào có vạch. Chuyện gì đã xảy ra, và với những độ cao ấy bạn vẫn viết được gì?
:::

::: check chk:f7-11-template-letters
Năm vạch thấp nhất của một bản gel nằm ở các làn C, C, A, T, G. Ở những chỗ ấy mạch khuôn có những chữ nào?
:::
